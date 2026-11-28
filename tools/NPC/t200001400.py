# -*- coding: utf-8 -*-
def t200001400_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t200001400_x7(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=20, val5=20, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t200001400_1000():
    """State 0,2"""
    assert t200001400_x37()
    """State 1"""
    EndMachine(1000)
    Quit()

def t200001400_2000():
    """State 0,2,3"""
    assert t200001400_x38()
    """State 1"""
    EndMachine(2000)
    Quit()

def t200001400_x0(action2=22001000):
    """State 0,1"""
    # action:22001000:"Use a Larval Tear to accept rebirth?"
    OpenGenericDialog(DialogBoxType.CenterBottom2, action2, DialogResult.Leave, DialogBoxStyle.Unk, 2)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    if GetGenericDialogButtonResult() == DialogResult.Left:
        """State 3"""
        return 0
    else:
        """State 4"""
        return 1

def t200001400_x1(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag5) or GetEventFlag(flag10) or GetEventFlag(flag11) or GetEventFlag(flag12) or
                GetEventFlag(flag13))
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag10) and not GetEventFlag(flag11)
            and not GetEventFlag(flag12) and not GetEventFlag(flag13))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t200001400_x2():
    """State 0,1"""
    if not CheckSpecificPersonTalkHasEnded(0):
        """State 7"""
        ClearTalkProgressData()
        StopEventAnimWithoutForcingConversationEnd(0)
        """State 6"""
        ReportConversationEndToHavokBehavior()
    else:
        pass
    """State 2"""
    if CheckSpecificPersonGenericDialogIsOpen(0):
        """State 3"""
        ForceCloseGenericDialog()
    else:
        pass
    """State 4"""
    if CheckSpecificPersonMenuIsOpen(-1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0):
        """State 5"""
        ForceCloseMenu()
    else:
        pass
    """State 8"""
    return 0

def t200001400_x3():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t200001400_x4(action1=_):
    """State 0,1"""
    OpenGenericDialog(DialogBoxType.CenterBottom1, action1, DialogResult.Left, DialogBoxStyle.OrnateNoOptions, 1)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    return 0

def t200001400_x5(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t200001400_x21()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t200001400_x2()
    else:
        """State 4,7"""
        call = t200001400_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t200001400_x2()
    """State 9"""
    return 0

def t200001400_x6():
    """State 0,1"""
    assert t200001400_x2()
    """State 2"""
    return 0

def t200001400_x7(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=20, val5=20, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t200001400_x24(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t200001400_x23()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t200001400_x8(val1=5, val2=10, val3=12, val4=20, val5=20, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t200001400_x11(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t200001400_x15(val1=val1, z1=z1)
            def WhilePaused():
                ChangeCameraIf(GetDistanceToPlayer() > 2.5, -1)
                RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
                GiveSpEffectToPlayer(9640)
                SetLookAtEntityForTalkIf(mode1 == 1, -1, 0)
                SetLookAtEntityForTalkIf(mode2 == 1, 0, -1)
            def ExitPause():
                ChangeCamera(-1)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif IsAttackedBySomeone() and not DoesSelfHaveSpEffect(9626) and not DoesSelfHaveSpEffect(9627):
            pass
        elif GetEventFlag(flag8):
            Goto('L0')
        elif GetEventFlag(flag6) and not GetEventFlag(flag7) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t200001400_x17(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t200001400_x28() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t200001400_x13(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t200001400_x9(val2=10, val3=12):
    """State 0,1"""
    call = t200001400_x19(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t200001400_x5(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t200001400_x10(flag1=6000, val2=10, val3=12):
    """State 0,8"""
    assert t200001400_x36()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t200001400_x22()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t200001400_x2()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t200001400_x11(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t200001400_x12(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t200001400_x1(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t200001400_x12(machine1=_, val6=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val6
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t200001400_x13(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t200001400_x2()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t200001400_x14()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t200001400_x29()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t200001400_x14():
    """State 0,1"""
    assert t200001400_x12(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t200001400_x15(val1=5, z1=1):
    """State 0,2"""
    assert t200001400_x25()
    """State 1"""
    call = t200001400_x16()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t200001400_x27()
    """State 4"""
    return 0

def t200001400_x16():
    """State 0,1"""
    assert t200001400_x12(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t200001400_x17(val5=20):
    """State 0,1"""
    call = t200001400_x18()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t200001400_x28()
    """State 3"""
    return 0

def t200001400_x18():
    """State 0,1"""
    assert t200001400_x12(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t200001400_x19(val2=10, val3=12):
    """State 0,5"""
    assert t200001400_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t200001400_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t200001400_x30()
    """Unused"""
    """State 6"""
    return 0

def t200001400_x20():
    """State 0,2"""
    call = t200001400_x12(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t200001400_x21():
    """State 0,1"""
    assert t200001400_x12(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t200001400_x22():
    """State 0,1"""
    assert t200001400_x12(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t200001400_x23():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t200001400_x24(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=20, val5=20, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t200001400_x8(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t200001400_x10(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t200001400_x9(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t200001400_x35() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t200001400_x25():
    """State 0,1"""
    assert t200001400_x26()
    """State 2"""
    return 0

def t200001400_x26():
    """State 0,1"""
    assert t200001400_x12(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t200001400_x27():
    """State 0,1"""
    call = t200001400_x12(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t200001400_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t200001400_x28():
    """State 0,1"""
    call = t200001400_x12(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t200001400_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t200001400_x29():
    """State 0,1"""
    call = t200001400_x12(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t200001400_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t200001400_x30():
    """State 0,1"""
    call = t200001400_x12(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t200001400_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t200001400_x31(text2=_, mode4=1):
    """State 0,4"""
    assert t200001400_x3() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t200001400_x32(text1=_, flag9=_, mode3=1):
    """State 0,5"""
    assert t200001400_x33() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 4"""
    if mode3 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t200001400_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t200001400_x34():
    """State 0,1"""
    assert t200001400_x12(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t200001400_x35():
    """State 0,1"""
    assert t200001400_x2()
    """State 2"""
    return 0

def t200001400_x36():
    """State 0,1"""
    if CheckSpecificPersonGenericDialogIsOpen(0):
        """State 2"""
        ForceCloseGenericDialog()
    else:
        pass
    """State 3"""
    if CheckSpecificPersonMenuIsOpen(-1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0):
        """State 4"""
        ForceCloseMenu()
    else:
        pass
    """State 5"""
    return 0

def t200001400_x37():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(20010, -1)
    assert t200001400_x40()
    """State 2"""
    return 0

def t200001400_x38():
    """State 0,1"""
    assert t200001400_x41()
    """State 2"""
    return 0

def t200001400_x39():
    """State 0,6"""
    if not GetEventFlag(14002702):
        """State 7"""
        Label('L0')
        if not GetEventFlag(14009205):
            """State 57"""
            # talk:20001000:"Ah...thou..."
            # talk:20001001:"Is it thy wish to be born anew?"
            # talk:20001002:"To become a sweeting, reborn of my beloved egg?"
            assert t200001400_x31(text2=20001000, mode4=1)
        elif not GetEventFlag(14002703) and GetEventFlag(14009206):
            """State 58"""
            # talk:20001100:"Ah...thou..."
            # talk:20001101:"Is it thy wish to yet again be born anew?"
            assert t200001400_x31(text2=20001100, mode4=1)
        else:
            """State 59"""
            # talk:20001400:"Ah...thou..."
            # talk:20001401:"Art thou now assured of thy want, to be born anew?"
            assert t200001400_x31(text2=20001400, mode4=1)
            """State 12"""
            SetEventFlag(14002703, FlagState.Off)
        """State 8"""
        SetEventFlag(14009205, FlagState.On)
        """State 46"""
        if not GetEventFlag(3468):
            pass
        else:
            """State 47"""
            SetEventFlag(14009210, FlagState.On)
        while True:
            """State 1"""
            ClearPreviousMenuSelection()
            ClearTalkListData()
            """State 15"""
            # action:22000000:"Rebirth"
            AddTalkListData(1, 22000000, -1)
            # action:22000001:"Cosmetics"
            AddTalkListData(2, 22000001, -1)
            # action:22000002:"Leave"
            AddTalkListData(99, 22000002, -1)
            """State 3"""
            ShowShopMessage(TalkOptionsType.Regular)
            """State 4"""
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 2"""
            if GetTalkListEntryResult() == 1:
                """State 32"""
                if GetEventFlag(14002702):
                    pass
                else:
                    """State 26"""
                    # goods:8185:Larval Tear
                    # goods:2008033:Larval Tear
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 8185, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 2008033, CompareType.GreaterOrEqual, 1,
                        False)):
                        """State 63"""
                        # action:22001000:"Use a Larval Tear to accept rebirth?"
                        call = t200001400_x0(action2=22001000)
                        if call.Done() and GetGenericDialogButtonResult() == DialogResult.Left:
                            """State 34"""
                            pass
                        elif call.Done():
                            continue
                    else:
                        """State 65"""
                        # action:22001002:"A Larval Tear is required for rebirth"
                        assert t200001400_x4(action1=22001002)
                        continue
                """State 62"""
                # talk:20001200:"Now, bear this sweeting into life anew."
                assert t200001400_x31(text2=20001200, mode4=1)
                """State 16"""
                TurnCharacterToFaceEntity(-1, 10000, -1, -1)
                ReallocateAttributes()
                ClearTalkActionState()
                assert GetCurrentStateElapsedFrames() > 1 and GetWhetherChrEventAnimHasEnded(10000)
                """State 49"""
                def WhilePaused():
                    GiveSpEffectToPlayer(9614)
                assert not (CheckSpecificPersonMenuIsOpen(19, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
                """State 17"""
                if DidYouDoSomethingInTheMenu(2):
                    """State 21,48"""
                    def WhilePaused():
                        GiveSpEffectToPlayer(9616)
                    assert DoesPlayerHaveSpEffect(9617)
                    """State 37"""
                    if not GetEventFlag(60839):
                        """State 36"""
                        # gesture:97:Balled Up
                        AcquireGesture(97)
                        SetEventFlag(60839, FlagState.On)
                    else:
                        """State 38"""
                        pass
                    """State 22"""
                    if not GetEventFlag(14002702):
                        """State 19,52"""
                        # goods:8185:Larval Tear
                        if ComparePlayerInventoryNumber(ItemType.Goods, 8185, CompareType.GreaterOrEqual, 1, False):
                            """State 53,25"""
                            SetEventFlagValue(14009220, 10, GetEventFlagValue(14009220, 10) + 1)
                            # goods:8185:Larval Tear
                            PlayerEquipmentQuantityChange(ItemType.Goods, 8185, -1)
                        else:
                            """State 54,55"""
                            SetEventFlagValue(14009220, 10, GetEventFlagValue(14009220, 10) + 1)
                            # goods:2008033:Larval Tear
                            PlayerEquipmentQuantityChange(ItemType.Goods, 2008033, -1)
                    else:
                        """State 20"""
                        pass
                    """State 24"""
                    SetEventFlag(14009206, FlagState.On)
                    """State 23"""
                    SetEventFlag(14002702, FlagState.On)
                    """State 13"""
                    RequestSave(0)
                    if GetEventFlagValue(14009220, 10) > 5:
                        """State 61"""
                        # talk:20001600:"Ah, thou'rt now a sweeting full fine and fair."
                        # talk:20001601:"My thanks. For being born of my beloved egg, time and time again."
                        assert t200001400_x31(text2=20001600, mode4=1)
                        """State 14"""
                        SetEventFlag(14009207, FlagState.On)
                    else:
                        """State 29"""
                        pass
                    """State 51"""
                    assert not DoesPlayerHaveSpEffect(9617)
                else:
                    """State 33"""
                    if GetEventFlag(14002702):
                        pass
                    else:
                        """State 35,18,64"""
                        # action:22001001:"Since you weren't reborn with new attributes,\nthe Larval Tear was not spent"
                        assert t200001400_x4(action1=22001001)
            elif GetTalkListEntryResult() == 2:
                """State 27"""
                TurnCharacterToFaceEntity(-1, 10000, -1, -1)
                OpenCharaMakeMenu(0)
                ClearTalkActionState()
                assert GetCurrentStateElapsedFrames() > 1 and GetWhetherChrEventAnimHasEnded(10000)
                """State 50"""
                def WhilePaused():
                    GiveSpEffectToPlayer(9614)
                assert not (CheckSpecificPersonMenuIsOpen(16, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
                """State 28,42"""
                if DidYouDoSomethingInTheMenu(1):
                    """State 40"""
                    if not GetEventFlag(60839):
                        """State 39"""
                        # gesture:97:Balled Up
                        AcquireGesture(97)
                        SetEventFlag(60839, FlagState.On)
                    else:
                        """State 41"""
                        pass
                else:
                    """State 43"""
                    pass
            else:
                """State 5,30"""
                if not GetEventFlag(14002702):
                    """State 60"""
                    # talk:20001300:"Be not alarmed, nor afeard."
                    # talk:20001301:"I would birth thee as a sweeting, fair and fine."
                    assert t200001400_x31(text2=20001300, mode4=1)
                    """State 9"""
                    SetEventFlag(14002703, FlagState.On)
                    break
                else:
                    """State 31"""
                    break
    else:
        """State 44"""
        if not GetEventFlag(14009207):
            """State 56"""
            # talk:20001500:"Ah, it seemeth thou'rt a sweeting rather fair."
            # talk:20001501:"And if thou wert born anew once more, thou wouldst be fairer still."
            # talk:20001502:"Ye will be countless born, forever."
            assert t200001400_x31(text2=20001500, mode4=1)
            """State 10"""
            SetEventFlag(14002704, FlagState.On)
            """State 11"""
            SetEventFlag(14002702, FlagState.Off)
        else:
            """State 45"""
            SetEventFlag(14002702, FlagState.Off)
            Goto('L0')
    """State 66"""
    return 0

def t200001400_x40():
    """State 0,1"""
    assert t200001400_x39()
    """State 2"""
    return 0

def t200001400_x41():
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6000:"Talk"
        call = t200001400_x1(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                             flag4=6000)
        if call.Done():
            break
        elif GetEventFlag(14002705) and not GetEventFlag(14009205) and not GetEventFlag(3468) and not GetEventFlag(14002700):
            pass
        elif GetEventFlag(14002706) and not GetEventFlag(14009210) and GetEventFlag(3468) and not GetEventFlag(14002701):
            Goto('L0')
        """State 4"""
        # talk:20000900:"Where did ye flee, my sweetings?"
        # talk:20000901:"Come out, from whence ye hide. There are books and light aplenty."
        # talk:20000902:"Dither not; come out say I!"
        # talk:20000903:"Or will ye be gravestones? To be better born anew?"
        call = t200001400_x32(text1=20000900, flag9=14002700, mode3=1)
        if call.Done():
            continue
        elif GetDistanceToPlayer() > 20 or GetEventFlag(14009205):
            """State 1"""
            continue
        """State 5"""
        Label('L0')
        # talk:20003000:"Where did ye flee, my sweetings?"
        # talk:20003001:"Come out, from whence ye hide. Of the dark, be not afeard."
        # talk:20003002:"My beloved egg is with us. Come out, I prithee."
        call = t200001400_x32(text1=20003000, flag9=14002701, mode3=1)
        if call.Done():
            pass
        elif GetDistanceToPlayer() > 20 or GetEventFlag(14009210):
            """State 2"""
            pass
    """State 6"""
    return 0

