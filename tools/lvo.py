"""Histogram the  jsr d(a6)  offsets in a hunk file's code, and name them.

A negative displacement off A6 is an Amiga library vector.  The same offset
means different things in different libraries, so every offset is printed
with every library that defines one there; where the disc only opens one
library that defines it, the reading is unambiguous.  That is enough to
answer the two questions of checklist section 4 -- how much OS is being
used, and which of the five CD32 modules are actually called.

Usage: lvo.py <hunkfile>
"""
import sys, struct, collections
from hunk import parse

# Offsets and names as in Commodore's own headers (NDK 3.x, inline/*.h).  An earlier version of these
# tables was written from memory and most of its entries were shifted.
EXEC = {
    -30: 'Supervisor', -72: 'InitCode', -78: 'InitStruct', -84:
    'MakeLibrary', -90: 'MakeFunctions', -96: 'FindResident', -102:
    'InitResident', -108: 'Alert', -114: 'Debug', -120: 'Disable', -126:
    'Enable', -132: 'Forbid', -138: 'Permit', -144: 'SetSR', -150:
    'SuperState', -156: 'UserState', -162: 'SetIntVector', -168:
    'AddIntServer', -174: 'RemIntServer', -180: 'Cause', -186: 'Allocate',
    -192: 'Deallocate', -198: 'AllocMem', -204: 'AllocAbs', -210: 'FreeMem',
    -216: 'AvailMem', -222: 'AllocEntry', -228: 'FreeEntry', -234: 'Insert',
    -240: 'AddHead', -246: 'AddTail', -252: 'Remove', -258: 'RemHead', -264:
    'RemTail', -270: 'Enqueue', -276: 'FindName', -282: 'AddTask', -288:
    'RemTask', -294: 'FindTask', -300: 'SetTaskPri', -306: 'SetSignal',
    -312: 'SetExcept', -318: 'Wait', -324: 'Signal', -330: 'AllocSignal',
    -336: 'FreeSignal', -342: 'AllocTrap', -348: 'FreeTrap', -354:
    'AddPort', -360: 'RemPort', -366: 'PutMsg', -372: 'GetMsg', -378:
    'ReplyMsg', -384: 'WaitPort', -390: 'FindPort', -396: 'AddLibrary',
    -402: 'RemLibrary', -408: 'OldOpenLibrary', -414: 'CloseLibrary', -420:
    'SetFunction', -426: 'SumLibrary', -432: 'AddDevice', -438: 'RemDevice',
    -444: 'OpenDevice', -450: 'CloseDevice', -456: 'DoIO', -462: 'SendIO',
    -468: 'CheckIO', -474: 'WaitIO', -480: 'AbortIO', -486: 'AddResource',
    -492: 'RemResource', -498: 'OpenResource', -522: 'RawDoFmt', -528:
    'GetCC', -534: 'TypeOfMem', -540: 'Procure', -546: 'Vacate', -552:
    'OpenLibrary', -558: 'InitSemaphore', -564: 'ObtainSemaphore', -570:
    'ReleaseSemaphore', -576: 'AttemptSemaphore', -582:
    'ObtainSemaphoreList', -588: 'ReleaseSemaphoreList', -594:
    'FindSemaphore', -600: 'AddSemaphore', -606: 'RemSemaphore', -612:
    'SumKickData', -618: 'AddMemList', -624: 'CopyMem', -630:
    'CopyMemQuick', -636: 'CacheClearU', -642: 'CacheClearE', -648:
    'CacheControl', -654: 'CreateIORequest', -660: 'DeleteIORequest', -666:
    'CreateMsgPort', -672: 'DeleteMsgPort', -678: 'ObtainSemaphoreShared',
    -684: 'AllocVec', -690: 'FreeVec', -696: 'CreatePool', -702:
    'DeletePool', -708: 'AllocPooled', -714: 'FreePooled', -720:
    'AttemptSemaphoreShared', -726: 'ColdReboot', -732: 'StackSwap', -762:
    'CachePreDMA', -768: 'CachePostDMA', -774: 'AddMemHandler', -780:
    'RemMemHandler', -786: 'ObtainQuickVector', -828: 'NewMinList', -852:
    'AVL_AddNode', -858: 'AVL_RemNodeByAddress', -864: 'AVL_RemNodeByKey',
    -870: 'AVL_FindNode', -876: 'AVL_FindPrevNodeByAddress', -882:
    'AVL_FindPrevNodeByKey', -888: 'AVL_FindNextNodeByAddress', -894:
    'AVL_FindNextNodeByKey', -900: 'AVL_FindFirstNode', -906:
    'AVL_FindLastNode'
}
DOS = {
    -30: 'Open', -36: 'Close', -42: 'Read', -48: 'Write', -54: 'Input', -60:
    'Output', -66: 'Seek', -72: 'DeleteFile', -78: 'Rename', -84: 'Lock',
    -90: 'UnLock', -96: 'DupLock', -102: 'Examine', -108: 'ExNext', -114:
    'Info', -120: 'CreateDir', -126: 'CurrentDir', -132: 'IoErr', -138:
    'CreateProc', -144: 'Exit', -150: 'LoadSeg', -156: 'UnLoadSeg', -174:
    'DeviceProc', -180: 'SetComment', -186: 'SetProtection', -192:
    'DateStamp', -198: 'Delay', -204: 'WaitForChar', -210: 'ParentDir',
    -216: 'IsInteractive', -222: 'Execute', -228: 'AllocDosObject', -234:
    'FreeDosObject', -240: 'DoPkt', -246: 'SendPkt', -252: 'WaitPkt', -258:
    'ReplyPkt', -264: 'AbortPkt', -270: 'LockRecord', -276: 'LockRecords',
    -282: 'UnLockRecord', -288: 'UnLockRecords', -294: 'SelectInput', -300:
    'SelectOutput', -306: 'FGetC', -312: 'FPutC', -318: 'UnGetC', -324:
    'FRead', -330: 'FWrite', -336: 'FGets', -342: 'FPuts', -348: 'VFWritef',
    -354: 'VFPrintf', -360: 'Flush', -366: 'SetVBuf', -372: 'DupLockFromFH',
    -378: 'OpenFromLock', -384: 'ParentOfFH', -390: 'ExamineFH', -396:
    'SetFileDate', -402: 'NameFromLock', -408: 'NameFromFH', -414:
    'SplitName', -420: 'SameLock', -426: 'SetMode', -432: 'ExAll', -438:
    'ReadLink', -444: 'MakeLink', -450: 'ChangeMode', -456: 'SetFileSize',
    -462: 'SetIoErr', -468: 'Fault', -474: 'PrintFault', -480:
    'ErrorReport', -492: 'Cli', -498: 'CreateNewProc', -504: 'RunCommand',
    -510: 'GetConsoleTask', -516: 'SetConsoleTask', -522: 'GetFileSysTask',
    -528: 'SetFileSysTask', -534: 'GetArgStr', -540: 'SetArgStr', -546:
    'FindCliProc', -552: 'MaxCli', -558: 'SetCurrentDirName', -564:
    'GetCurrentDirName', -570: 'SetProgramName', -576: 'GetProgramName',
    -582: 'SetPrompt', -588: 'GetPrompt', -594: 'SetProgramDir', -600:
    'GetProgramDir', -606: 'SystemTagList', -612: 'AssignLock', -618:
    'AssignLate', -624: 'AssignPath', -630: 'AssignAdd', -636:
    'RemAssignList', -642: 'GetDeviceProc', -648: 'FreeDeviceProc', -654:
    'LockDosList', -660: 'UnLockDosList', -666: 'AttemptLockDosList', -672:
    'RemDosEntry', -678: 'AddDosEntry', -684: 'FindDosEntry', -690:
    'NextDosEntry', -696: 'MakeDosEntry', -702: 'FreeDosEntry', -708:
    'IsFileSystem', -714: 'Format', -720: 'Relabel', -726: 'Inhibit', -732:
    'AddBuffers', -738: 'CompareDates', -744: 'DateToStr', -750:
    'StrToDate', -756: 'InternalLoadSeg', -762: 'InternalUnLoadSeg', -768:
    'NewLoadSeg', -774: 'AddSegment', -780: 'FindSegment', -786:
    'RemSegment', -792: 'CheckSignal', -798: 'ReadArgs', -804: 'FindArg',
    -810: 'ReadItem', -816: 'StrToLong', -822: 'MatchFirst', -828:
    'MatchNext', -834: 'MatchEnd', -840: 'ParsePattern', -846:
    'MatchPattern', -858: 'FreeArgs', -870: 'FilePart', -876: 'PathPart',
    -882: 'AddPart', -888: 'StartNotify', -894: 'EndNotify', -900: 'SetVar',
    -906: 'GetVar', -912: 'DeleteVar', -918: 'FindVar', -930:
    'CliInitNewcli', -936: 'CliInitRun', -942: 'WriteChars', -948: 'PutStr',
    -954: 'VPrintf', -966: 'ParsePatternNoCase', -972: 'MatchPatternNoCase',
    -984: 'SameDevice', -990: 'ExAllEnd', -996: 'SetOwner'
}
GFX = {
    -30: 'BltBitMap', -36: 'BltTemplate', -42: 'ClearEOL', -48:
    'ClearScreen', -54: 'TextLength', -60: 'Text', -66: 'SetFont', -72:
    'OpenFont', -78: 'CloseFont', -84: 'AskSoftStyle', -90: 'SetSoftStyle',
    -96: 'AddBob', -102: 'AddVSprite', -108: 'DoCollision', -114:
    'DrawGList', -120: 'InitGels', -126: 'InitMasks', -132: 'RemIBob', -138:
    'RemVSprite', -144: 'SetCollision', -150: 'SortGList', -156:
    'AddAnimOb', -162: 'Animate', -168: 'GetGBuffers', -174: 'InitGMasks',
    -180: 'DrawEllipse', -186: 'AreaEllipse', -192: 'LoadRGB4', -198:
    'InitRastPort', -204: 'InitVPort', -210: 'MrgCop', -216: 'MakeVPort',
    -222: 'LoadView', -228: 'WaitBlit', -234: 'SetRast', -240: 'Move', -246:
    'Draw', -252: 'AreaMove', -258: 'AreaDraw', -264: 'AreaEnd', -270:
    'WaitTOF', -276: 'QBlit', -282: 'InitArea', -288: 'SetRGB4', -294:
    'QBSBlit', -300: 'BltClear', -306: 'RectFill', -312: 'BltPattern', -318:
    'ReadPixel', -324: 'WritePixel', -330: 'Flood', -336: 'PolyDraw', -342:
    'SetAPen', -348: 'SetBPen', -354: 'SetDrMd', -360: 'InitView', -366:
    'CBump', -372: 'CMove', -378: 'CWait', -384: 'VBeamPos', -390:
    'InitBitMap', -396: 'ScrollRaster', -402: 'WaitBOVP', -408: 'GetSprite',
    -414: 'FreeSprite', -420: 'ChangeSprite', -426: 'MoveSprite', -432:
    'LockLayerRom', -438: 'UnlockLayerRom', -444: 'SyncSBitMap', -450:
    'CopySBitMap', -456: 'OwnBlitter', -462: 'DisownBlitter', -468:
    'InitTmpRas', -474: 'AskFont', -480: 'AddFont', -486: 'RemFont', -492:
    'AllocRaster', -498: 'FreeRaster', -504: 'AndRectRegion', -510:
    'OrRectRegion', -516: 'NewRegion', -522: 'ClearRectRegion', -528:
    'ClearRegion', -534: 'DisposeRegion', -540: 'FreeVPortCopLists', -546:
    'FreeCopList', -552: 'ClipBlit', -558: 'XorRectRegion', -564:
    'FreeCprList', -570: 'GetColorMap', -576: 'FreeColorMap', -582:
    'GetRGB4', -588: 'ScrollVPort', -594: 'UCopperListInit', -600:
    'FreeGBuffers', -606: 'BltBitMapRastPort', -612: 'OrRegionRegion', -618:
    'XorRegionRegion', -624: 'AndRegionRegion', -630: 'SetRGB4CM', -636:
    'BltMaskBitMapRastPort', -654: 'AttemptLockLayerRom', -660: 'GfxNew',
    -666: 'GfxFree', -672: 'GfxAssociate', -678: 'BitMapScale', -684:
    'ScalerDiv', -690: 'TextExtent', -696: 'TextFit', -702: 'GfxLookUp',
    -708: 'VideoControl', -714: 'OpenMonitor', -720: 'CloseMonitor', -726:
    'FindDisplayInfo', -732: 'NextDisplayInfo', -756: 'GetDisplayInfoData',
    -762: 'FontExtent', -768: 'ReadPixelLine8', -774: 'WritePixelLine8',
    -780: 'ReadPixelArray8', -786: 'WritePixelArray8', -792: 'GetVPModeID',
    -798: 'ModeNotAvailable', -810: 'EraseRect', -816: 'ExtendFont', -822:
    'StripFont', -828: 'CalcIVG', -834: 'AttachPalExtra', -840:
    'ObtainBestPenA', -852: 'SetRGB32', -858: 'GetAPen', -864: 'GetBPen',
    -870: 'GetDrMd', -876: 'GetOutlinePen', -882: 'LoadRGB32', -888:
    'SetChipRev', -894: 'SetABPenDrMd', -900: 'GetRGB32', -918:
    'AllocBitMap', -924: 'FreeBitMap', -930: 'GetExtSpriteA', -936:
    'CoerceMode', -942: 'ChangeVPBitMap', -948: 'ReleasePen', -954:
    'ObtainPen', -960: 'GetBitMapAttr', -966: 'AllocDBufInfo', -972:
    'FreeDBufInfo', -978: 'SetOutlinePen', -984: 'SetWriteMask', -990:
    'SetMaxPen', -996: 'SetRGB32CM', -1002: 'ScrollRasterBF', -1008:
    'FindColor', -1020: 'AllocSpriteDataA', -1026: 'ChangeExtSpriteA',
    -1032: 'FreeSpriteData', -1038: 'SetRPAttrsA', -1044: 'GetRPAttrsA',
    -1050: 'BestModeIDA', -1056: 'WriteChunkyPixels'
}
INT = {
    -30: 'OpenIntuition', -36: 'Intuition', -42: 'AddGadget', -48:
    'ClearDMRequest', -54: 'ClearMenuStrip', -60: 'ClearPointer', -66:
    'CloseScreen', -72: 'CloseWindow', -78: 'CloseWorkBench', -84:
    'CurrentTime', -90: 'DisplayAlert', -96: 'DisplayBeep', -102:
    'DoubleClick', -108: 'DrawBorder', -114: 'DrawImage', -120:
    'EndRequest', -126: 'GetDefPrefs', -132: 'GetPrefs', -138:
    'InitRequester', -144: 'ItemAddress', -150: 'ModifyIDCMP', -156:
    'ModifyProp', -162: 'MoveScreen', -168: 'MoveWindow', -174: 'OffGadget',
    -180: 'OffMenu', -186: 'OnGadget', -192: 'OnMenu', -198: 'OpenScreen',
    -204: 'OpenWindow', -210: 'OpenWorkBench', -216: 'PrintIText', -222:
    'RefreshGadgets', -228: 'RemoveGadget', -234: 'ReportMouse', -240:
    'Request', -246: 'ScreenToBack', -252: 'ScreenToFront', -258:
    'SetDMRequest', -264: 'SetMenuStrip', -270: 'SetPointer', -276:
    'SetWindowTitles', -282: 'ShowTitle', -288: 'SizeWindow', -294:
    'ViewAddress', -300: 'ViewPortAddress', -306: 'WindowToBack', -312:
    'WindowToFront', -318: 'WindowLimits', -324: 'SetPrefs', -330:
    'IntuiTextLength', -336: 'WBenchToBack', -342: 'WBenchToFront', -348:
    'AutoRequest', -354: 'BeginRefresh', -360: 'BuildSysRequest', -366:
    'EndRefresh', -372: 'FreeSysRequest', -378: 'MakeScreen', -384:
    'RemakeDisplay', -390: 'RethinkDisplay', -396: 'AllocRemember', -408:
    'FreeRemember', -414: 'LockIBase', -420: 'UnlockIBase', -426:
    'GetScreenData', -432: 'RefreshGList', -438: 'AddGList', -444:
    'RemoveGList', -450: 'ActivateWindow', -456: 'RefreshWindowFrame', -462:
    'ActivateGadget', -468: 'NewModifyProp', -474: 'QueryOverscan', -480:
    'MoveWindowInFrontOf', -486: 'ChangeWindowBox', -492: 'SetEditHook',
    -498: 'SetMouseQueue', -504: 'ZipWindow', -510: 'LockPubScreen', -516:
    'UnlockPubScreen', -522: 'LockPubScreenList', -528:
    'UnlockPubScreenList', -534: 'NextPubScreen', -540:
    'SetDefaultPubScreen', -546: 'SetPubScreenModes', -552:
    'PubScreenStatus', -558: 'ObtainGIRPort', -564: 'ReleaseGIRPort', -570:
    'GadgetMouse', -582: 'GetDefaultPubScreen', -588: 'EasyRequestArgs',
    -594: 'BuildEasyRequestArgs', -600: 'SysReqHandler', -606:
    'OpenWindowTagList', -612: 'OpenScreenTagList', -618: 'DrawImageState',
    -624: 'PointInImage', -630: 'EraseImage', -636: 'NewObjectA', -642:
    'DisposeObject', -648: 'SetAttrsA', -654: 'GetAttr', -660:
    'SetGadgetAttrsA', -666: 'NextObject', -678: 'MakeClass', -684:
    'AddClass', -690: 'GetScreenDrawInfo', -696: 'FreeScreenDrawInfo', -702:
    'ResetMenuStrip', -708: 'RemoveClass', -714: 'FreeClass', -768:
    'AllocScreenBuffer', -774: 'FreeScreenBuffer', -780:
    'ChangeScreenBuffer', -786: 'ScreenDepth', -792: 'ScreenPosition', -798:
    'ScrollWindowRaster', -804: 'LendMenus', -810: 'DoGadgetMethodA', -816:
    'SetWindowPointerA', -822: 'TimedDisplayAlert', -828: 'HelpControl'
}
LOWLEVEL = {
    -30: 'ReadJoyPort', -36: 'GetLanguageSelection', -48: 'GetKey', -54:
    'QueryKeys', -60: 'AddKBInt', -66: 'RemKBInt', -72: 'SystemControlA',
    -78: 'AddTimerInt', -84: 'RemTimerInt', -90: 'StopTimerInt', -96:
    'StartTimerInt', -102: 'ElapsedTime', -108: 'AddVBlankInt', -114:
    'RemVBlankInt', -132: 'SetJoyPortAttrsA'
}
NONVOL = {
    -30: 'GetCopyNV', -36: 'FreeNVData', -42: 'StoreNV', -48: 'DeleteNV',
    -54: 'GetNVInfo', -60: 'GetNVList', -66: 'SetNVProtection'
}
LIBS = [('exec', EXEC), ('dos', DOS), ('graphics', GFX), ('intuition', INT),
        ('lowlevel', LOWLEVEL), ('nonvolatile', NONVOL)]


def histogram(body, only=None):
    h = collections.Counter()
    for op in (b'\x4e\xae', b'\x4e\xee'):
        i = 0
        while True:
            i = body.find(op, i)
            if i < 0 or i + 4 > len(body):
                break
            v = struct.unpack_from('>h', body, i + 2)[0]
            if -1200 < v < 0:
                h[v] += 1
            i += 2
    return h


if __name__ == '__main__':
    d = open(sys.argv[1], 'rb').read()
    h = parse(d)
    body = b''.join(d[k['off']:k['off'] + k['size']] for k in h['hunks']
                    if k['size'])
    hist = histogram(body)
    print('%s: %d calls through a6, %d distinct offsets'
          % (sys.argv[1], sum(hist.values()), len(hist)))
    for off in sorted(hist):
        names = ['%s:%s' % (n, t[off]) for n, t in LIBS if off in t]
        print('  %5d(a6)  x%-4d %s' % (off, hist[off], '  '.join(names)))
