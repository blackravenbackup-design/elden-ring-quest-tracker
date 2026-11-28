# -*- coding: utf-8 -*-
def t415006100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t415006100_x6(flag8=4383, flag9=4381, flag10=4382, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag11=6000, flag12=6001, flag13=6000, flag14=6000, flag15=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1)
    Quit()

def t415006100_1000():
    """State 0,2,3"""
    assert t415006100_x39()
    """State 1"""
    EndMachine(1000)
    Quit()

def t415006100_2000():
    """State 0,2,3"""
    assert t415006100_x40()
    """State 1"""
    EndMachine(2000)
    Quit()

def t415006100_x0(actionbutton1=6000, flag12=6001, flag16=6000, flag17=6000, flag18=6000, flag19=6000, flag11=_):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag12) or GetEventFlag(flag16) or GetEventFlag(flag17) or GetEventFlag(flag18) or
                GetEventFlag(flag19))
        """State 4"""
        assert not GetEventFlag(flag11)
        """State 2"""
        if (GetEventFlag(flag11) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag12) and not GetEventFlag(flag16) and not GetEventFlag(flag17)
            and not GetEventFlag(flag18) and not GetEventFlag(flag19))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t415006100_x1():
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

def t415006100_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t415006100_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t415006100_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t415006100_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t415006100_x1()
    else:
        """State 4,7"""
        call = t415006100_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t415006100_x1()
    """State 9"""
    return 0

def t415006100_x5():
    """State 0,1"""
    assert t415006100_x1()
    """State 2"""
    return 0

def t415006100_x6(flag8=4383, flag9=4381, flag10=4382, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag11=6000, flag12=6001, flag13=6000, flag14=6000, flag15=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t415006100_x23(flag8=flag8, flag9=flag9, flag10=flag10, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag11=flag11, flag12=flag12, flag13=flag13,
                              flag14=flag14, flag15=flag15, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t415006100_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t415006100_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag11=6000, flag12=6001, flag13=6000,
                  flag14=6000, flag15=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t415006100_x10(actionbutton1=actionbutton1, flag11=flag11, flag12=flag12, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t415006100_x14(val1=val1, z1=z1)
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
        elif GetEventFlag(flag15):
            Goto('L0')
        elif GetEventFlag(flag13) and not GetEventFlag(flag14) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t415006100_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t415006100_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t415006100_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t415006100_x8(val2=10, val3=12):
    """State 0,1"""
    call = t415006100_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t415006100_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t415006100_x9(flag8=4383, val2=10, val3=12):
    """State 0,8"""
    assert t415006100_x34()
    """State 1"""
    if GetEventFlag(flag8):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t415006100_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t415006100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t415006100_x10(actionbutton1=6000, flag11=6000, flag12=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t415006100_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t415006100_x0(actionbutton1=actionbutton1, flag12=flag12, flag16=6000, flag17=6000, flag18=6000,
                flag19=6000, flag11=flag11))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t415006100_x11(machine1=_, val6=_):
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

def t415006100_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t415006100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t415006100_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t415006100_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t415006100_x13():
    """State 0,1"""
    assert t415006100_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t415006100_x14(val1=5, z1=1):
    """State 0,2"""
    assert t415006100_x24()
    """State 1"""
    call = t415006100_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t415006100_x26()
    """State 4"""
    return 0

def t415006100_x15():
    """State 0,1"""
    assert t415006100_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t415006100_x16(val5=12):
    """State 0,1"""
    call = t415006100_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t415006100_x27()
    """State 3"""
    return 0

def t415006100_x17():
    """State 0,1"""
    assert t415006100_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t415006100_x18(val2=10, val3=12):
    """State 0,5"""
    assert t415006100_x34()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t415006100_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t415006100_x29()
    """Unused"""
    """State 6"""
    return 0

def t415006100_x19():
    """State 0,2"""
    call = t415006100_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t415006100_x20():
    """State 0,1"""
    assert t415006100_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t415006100_x21():
    """State 0,1"""
    assert t415006100_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t415006100_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t415006100_x23(flag8=4383, flag9=4381, flag10=4382, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag11=6000, flag12=6001, flag13=6000, flag14=6000, flag15=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t415006100_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag11=flag11, flag12=flag12, flag13=flag13, flag14=flag14, flag15=flag15, z1=z1,
                             z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag8):
            """State 3"""
            Label('L0')
            call = t415006100_x9(flag8=flag8, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag8):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag9) or GetEventFlag(flag10):
            """State 2"""
            call = t415006100_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag8):
                Goto('L0')
            elif not GetEventFlag(flag9) and not GetEventFlag(flag10):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t415006100_x33() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t415006100_x24():
    """State 0,1"""
    assert t415006100_x25()
    """State 2"""
    return 0

def t415006100_x25():
    """State 0,1"""
    assert t415006100_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t415006100_x26():
    """State 0,1"""
    call = t415006100_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t415006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t415006100_x27():
    """State 0,1"""
    call = t415006100_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t415006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t415006100_x28():
    """State 0,1"""
    call = t415006100_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t415006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t415006100_x29():
    """State 0,1"""
    call = t415006100_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t415006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t415006100_x30(text1=_, flag1=_, mode4=1):
    """State 0,5"""
    assert t415006100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
    """State 6"""
    return 0

def t415006100_x31(text7=_, mode3=1):
    """State 0,4"""
    assert t415006100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text7, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t415006100_x32():
    """State 0,1"""
    assert t415006100_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t415006100_x33():
    """State 0,1"""
    assert t415006100_x1()
    """State 2"""
    return 0

def t415006100_x34():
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

def t415006100_x35(flag6=2045429274, flag7=-1, text5=115115000, text6=115116000):
    """State 0,1"""
    if not GetEventFlag(flag6):
        """State 2,4"""
        assert t415006100_x30(text1=text5, flag1=flag6, mode4=1)
    else:
        """State 3,5"""
        assert t415006100_x30(text1=text6, flag1=flag7, mode4=1)
    """State 6"""
    return 0

def t415006100_x36(action1=24150000, action2=24150001, action3=24150002):
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:24150000:"Put it behind you"
    AddTalkListData(1, action1, -1)
    # action:24150001:"Remain sad forever"
    AddTalkListData(2, action2, -1)
    # action:24150002:"I don't know"
    AddTalkListData(3, action3, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,9"""
        return 0
    elif GetTalkListEntryResult() == 2:
        """State 6,10"""
        return 1
    elif GetTalkListEntryResult() == 3:
        """State 8,11"""
        return 2
    else:
        """State 7,12"""
        return 3

def t415006100_x37(flag3=_, flag4=_, flag5=_, text2=_, text3=_, text4=_):
    """State 0,1"""
    if not GetEventFlag(flag4):
        """State 2,6"""
        assert t415006100_x30(text1=text2, flag1=flag4, mode4=1)
        """State 3"""
        SetEventFlag(flag3, FlagState.On)
    elif not GetEventFlag(flag3):
        """State 4,7"""
        assert t415006100_x30(text1=text3, flag1=flag3, mode4=1)
    else:
        """State 5,8"""
        assert t415006100_x30(text1=text4, flag1=flag5, mode4=1)
    """State 9"""
    return 0

def t415006100_x38():
    """State 0,1"""
    OpenSellShop(-1, -1)
    """State 2"""
    assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 3"""
    return 0

def t415006100_x39():
    """State 0,1"""
    if GetEventFlag(4385):
        """State 4"""
        call = t415006100_x56()
        def WhilePaused():
            RequestAnimation(90300, -1)
            SetLookAtEntityForTalk(-1, 10000)
            GiveSpEffectToSelf(9601)
        if call.Done():
            pass
        elif GetEventFlag(2045422711):
            """State 3,5"""
            assert t415006100_x1()
    elif GetEventFlag(4386):
        """State 2"""
        pass
    """State 6"""
    return 0

def t415006100_x40():
    """State 0,1"""
    if GetEventFlag(4385):
        """State 2,5"""
        # actionbutton:6000:"Talk"
        assert (t415006100_x0(actionbutton1=6000, flag12=6001, flag16=6000, flag17=6000, flag18=6000, flag19=6000,
                flag11=2045422711))
        """State 6"""
        return 0
    elif GetEventFlag(4386):
        """State 3,4"""
        Quit()

def t415006100_x41():
    """State 0,6"""
    # talk:115010000:"Hello there."
    # talk:115010001:"Together, we work."
    # talk:115010002:"Together, for Miquella the Kind."
    # talk:115010003:"Many things, we have found."
    # talk:115012000:"Welcome..."
    # talk:115011000:"Many things, we have found."
    assert (t415006100_x37(flag3=2045422713, flag4=2045429255, flag5=2045429256, text2=115010000, text3=115012000,
            text4=115011000))
    """State 1"""
    if not GetEventFlag(2045429267):
        """State 2,3"""
        SetEventFlag(2045429267, FlagState.On)
    else:
        """State 4"""
        pass
    """State 5,7"""
    assert t415006100_x49()
    """State 8"""
    return 0

def t415006100_x42():
    """State 0,1"""
    if not GetEventFlag(2045429267):
        """State 2,10"""
        # talk:115065000:"Hello there."
        # talk:115065001:"Together, we work."
        # talk:115065002:"Even if Kind Miquella's light is broken."
        # talk:115065003:"So, I find things. Many things."
        assert t415006100_x30(text1=115065000, flag1=2045429262, mode4=1)
        """State 3"""
        SetEventFlag(2045429267, FlagState.On)
        """State 5"""
        SetEventFlag(2045422714, FlagState.On)
    elif not GetEventFlag(2045422715) and not GetEventFlag(2045429264) and not GetEventFlag(2045429265):
        """State 4,11"""
        # talk:115060000:"I don't feel it. It's broken."
        # talk:115060001:"Kind Miquella's light is gone."
        # talk:115060002:"But I stand tall."
        # talk:115060003:"Together, we work."
        # talk:115060004:"Together, for Miquella the Kind."
        # talk:115062000:"Hello."
        # talk:115061000:"I never change."
        # talk:115061001:"Always friend to you."
        assert (t415006100_x37(flag3=2045422714, flag4=2045429262, flag5=2045429263, text2=115060000, text3=115062000,
                text4=115061000))
    elif GetEventFlag(2045429264):
        """State 6,14"""
        # talk:115081000:"Yes."
        # talk:115081001:"The unloved, every single one of us..."
        # talk:115081002:"can banish our pain forever."
        assert t415006100_x31(text7=115081000, mode3=1)
    elif GetEventFlag(2045429265):
        """State 8,15"""
        # talk:115091000:"Sad, forever and ever."
        assert t415006100_x31(text7=115091000, mode3=1)
    else:
        """State 9,12"""
        # talk:115111000:"I don't know how to be."
        assert t415006100_x31(text7=115111000, mode3=1)
    """State 7,13"""
    assert t415006100_x49()
    """State 16"""
    return 0

def t415006100_x43():
    """State 0,15"""
    ClearPreviousMenuSelection()
    while True:
        """State 1"""
        ClearTalkListData()
        """State 26"""
        assert t415006100_x51()
        """State 2"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 3"""
        if GetTalkListEntryResult() == 1:
            """State 4,27"""
            assert t415006100_x47(shop1=102250, shop2=102289)
            continue
        elif GetTalkListEntryResult() == 10:
            """State 5,16"""
            assert t415006100_x38()
            continue
        elif GetTalkListEntryResult() == 20:
            """State 6,17"""
            # talk:115020000:"I like finding things."
            # talk:115020001:"For you, Lady Leda, her allies, and the forager brood."
            # talk:115020002:"Things bring joy to all."
            assert t415006100_x30(text1=115020000, flag1=2045429257, mode4=1)
            continue
        elif GetTalkListEntryResult() == 30:
            """State 7,18"""
            # talk:115030000:"One of the forager brood was killed."
            # talk:115030001:"This thing, is a tragedy."
            # talk:115030002:"This thing, cannot be forgiven."
            assert t415006100_x30(text1=115030000, flag1=2045429258, mode4=1)
            continue
        elif GetTalkListEntryResult() == 40:
            """State 8,20"""
            # talk:115050000:"Oh, I know."
            # talk:115050001:"This is for you."
            # talk:115050002:"The forager brood"
            # talk:115050003:"give their thanks."
            # lot:106400:Forager Brood Cookbook [7]
            assert t415006100_x46(flag1=2045429261, text1=115050000, flag2=2045429268, lot1=106400)
        elif GetTalkListEntryResult() == 50:
            """State 9,25"""
            assert t415006100_x50()
            continue
        elif GetTalkListEntryResult() == 60:
            """State 11,21"""
            # talk:115055000:"Oh, I know."
            # talk:115055001:"Give this to Thiollier."
            # talk:115055002:"He asked me to find it."
            # talk:115055003:"I finally found it."
            # lot:106410:Black Syrup
            assert t415006100_x46(flag1=2045429271, text1=115055000, flag2=2045429272, lot1=106410)
        elif GetTalkListEntryResult() == 70:
            """State 12,22"""
            # talk:115056000:"You come often."
            # talk:115056001:"You enjoy things."
            # talk:115056002:"I like finding things."
            # talk:115056003:"I like you."
            assert t415006100_x30(text1=115056000, flag1=2045429273, mode4=1)
            continue
        elif GetTalkListEntryResult() == 80:
            """State 13,23"""
            # talk:115115000:"I don't know how to be."
            # talk:115115001:"Still. I have my brood."
            # talk:115115002:"I enjoy foraging."
            # talk:115115003:"It is enough."
            # talk:115116000:"I enjoy foraging."
            # talk:115116001:"It is enough."
            assert t415006100_x35(flag6=2045429274, flag7=-1, text5=115115000, text6=115116000)
            continue
        elif GetTalkListEntryResult() == 90:
            """State 14,24"""
            # talk:115120000:"My brood is no more."
            # talk:115120001:"No one comes to visit."
            # talk:115120002:"Not Lady Leda. Not Father Dane. Not Sir Ansbach."
            # talk:115120003:"Not Freyja. Not Thiollier. Not the hornsent."
            # talk:115120004:"Where have they all gone?"
            assert t415006100_x30(text1=115120000, flag1=2045429275, mode4=1)
            continue
        else:
            """State 10,19"""
            assert t415006100_x45()
        """State 28"""
        return 0

def t415006100_x44():
    """State 0,7"""
    # action:24150000:"Put it behind you"
    # action:24150001:"Remain sad forever"
    # action:24150002:"I don't know"
    call = t415006100_x36(action1=24150000, action2=24150001, action3=24150002)
    if call.Get() == 0:
        """State 1,10"""
        # talk:115080000:"Hm."
        # talk:115080001:"Maybe that's Kindly Miquella's love."
        # talk:115080002:"Love for all the unloved."
        # talk:115080003:"Love, to banish the pain."
        assert t415006100_x30(text1=115080000, flag1=2045429264, mode4=1)
        """State 6"""
        SetEventFlag(4895, FlagState.On)
    elif call.Get() == 1:
        """State 2,11"""
        # talk:115090000:"Hmm."
        # talk:115090001:"Sad, forever."
        # talk:115090002:"Sad, forever and ever."
        assert t415006100_x30(text1=115090000, flag1=2045429265, mode4=1)
        """State 3"""
        SetEventFlag(2045429266, FlagState.On)
    elif call.Get() == 2:
        """State 4,8"""
        # talk:115110000:"Mm."
        # talk:115110001:"I don't know either."
        assert t415006100_x30(text1=115110000, flag1=2045422715, mode4=1)
    elif call.Done():
        """State 5,9"""
        # talk:115110000:"Mm."
        # talk:115110001:"I don't know either."
        assert t415006100_x30(text1=115110000, flag1=2045422715, mode4=1)
    """State 12"""
    return 0

def t415006100_x45():
    """State 0,1,2"""
    if not GetEventFlag(4927):
        """State 3,19"""
        # talk:115013000:"Good bye."
        assert t415006100_x31(text7=115013000, mode3=1)
    else:
        """State 4,8"""
        if not GetEventFlag(9143):
            """State 9,5"""
            if not GetEventFlag(2045429264) and not GetEventFlag(2045429265):
                """State 6,20"""
                # talk:115130000:"Till we meet again."
                assert t415006100_x31(text7=115130000, mode3=1)
            else:
                """State 7,21"""
                # talk:115100000:"Good bye..."
                assert t415006100_x31(text7=115100000, mode3=1)
        else:
            """State 10,11"""
            if not GetEventFlag(2045429269):
                """State 12,22"""
                # talk:115121000:"Thank you."
                # talk:115121001:"No one comes to visit. Except you."
                assert t415006100_x30(text1=115121000, flag1=2045429269, mode4=1)
            else:
                """State 13,14"""
                ShuffleRNGSeed(10)
                """State 15"""
                SetRNGSeed()
                assert GetCurrentStateElapsedFrames() > 1
                """State 16"""
                if CompareRNGValue(CompareType.NotEqual, 4) == True:
                    """State 17,23"""
                    # talk:115121000:"Thank you."
                    # talk:115121001:"No one comes to visit. Except you."
                    assert t415006100_x31(text7=115121000, mode3=1)
                else:
                    """State 18,24"""
                    # talk:115130000:"Till we meet again."
                    assert t415006100_x31(text7=115130000, mode3=1)
    """State 25"""
    return 0

def t415006100_x46(flag1=_, text1=_, flag2=_, lot1=_):
    """State 0,2"""
    assert t415006100_x30(text1=text1, flag1=flag1, mode4=1)
    """State 1"""
    SetEventFlag(flag2, FlagState.On)
    """State 3"""
    assert t415006100_x3(lot1=lot1)
    """State 4"""
    return 0

def t415006100_x47(shop1=102250, shop2=102289):
    """State 0,9"""
    SetWorkValue(0, 0)
    """State 8"""
    SetWorkValueIf(GetEventFlag(2045429300), 0, 0)
    SetWorkValueIf(GetEventFlag(2045429301), 0, 1)
    SetWorkValueIf(GetEventFlag(2045429302), 0, 2)
    SetWorkValueIf(GetEventFlag(2045429303), 0, 2)
    """State 1"""
    ClearTalkActionState()
    """State 2"""
    OpenRegularShop(shop1, shop2)
    RecordPlayLog(5)
    while True:
        """State 3"""
        if DidYouDoSomethingInTheMenu(0):
            """State 11"""
            SetEventFlag(2045429276, FlagState.On)
            """State 4"""
            if not GetEventFlag(2045429303):
                """State 5,12"""
                assert t415006100_x48()
            else:
                """State 10"""
                pass
            """State 6"""
            ClearTalkActionState()
            assert GetCurrentStateElapsedFrames() > 1
        elif not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0)):
            """State 7,13"""
            return 0

def t415006100_x48():
    """State 0,1"""
    if f239() + GetWorkValue(0) < 1 and f239() + GetWorkValue(0) > 1:
        """State 2,3"""
        SetEventFlag(2045429301, FlagState.On)
        """State 4"""
        SetEventFlag(2045429300, FlagState.Off)
        SetEventFlag(2045429302, FlagState.Off)
        SetEventFlag(2045429303, FlagState.Off)
    elif f239() + GetWorkValue(0) < 2 and f239() + GetWorkValue(0) > 2:
        """State 5,6"""
        SetEventFlag(2045429302, FlagState.On)
        """State 7"""
        SetEventFlag(2045429300, FlagState.Off)
        SetEventFlag(2045429301, FlagState.Off)
        SetEventFlag(2045429303, FlagState.Off)
    elif f239() + GetWorkValue(0) > 3:
        """State 8,9"""
        SetEventFlag(2045429303, FlagState.On)
        """State 10"""
        SetEventFlag(2045429300, FlagState.Off)
        SetEventFlag(2045429301, FlagState.Off)
        SetEventFlag(2045429302, FlagState.Off)
        """State 11"""
        if not GetEventFlag(2045429322):
            """State 12"""
            pass
        else:
            """State 13,14"""
            SetEventFlag(2045429309, FlagState.On)
    """State 15"""
    return 0

def t415006100_x49():
    """State 0,1"""
    if not GetEventFlag(2045429309):
        """State 3,11"""
        if not GetEventFlag(2045429322):
            """State 12,4"""
            if not GetEventFlag(2045422717):
                """State 5,6"""
                SetEventFlag(2045422717, FlagState.On)
                """State 7"""
                if not GetEventFlag(2045429320):
                    """State 9,10"""
                    SetEventFlag(2045429320, FlagState.On)
                elif not GetEventFlag(2045429321):
                    """State 14,15"""
                    SetEventFlag(2045429321, FlagState.On)
                else:
                    """State 16,17"""
                    SetEventFlag(2045429322, FlagState.On)
                    """State 18"""
                    if (not GetEventFlag(2045429303) and not GetEventFlag(2045429304) and not GetEventFlag(2045429305)
                        and not GetEventFlag(2045429306) and not GetEventFlag(2045429307) and not GetEventFlag(2045429308)):
                        """State 19"""
                        pass
                    else:
                        """State 20,21"""
                        SetEventFlag(2045429309, FlagState.On)
            else:
                """State 8"""
                pass
        else:
            """State 13"""
            pass
    else:
        """State 2"""
        pass
    """State 22"""
    return 0

def t415006100_x50():
    """State 0,1"""
    # talk:115070000:"I don't know what to do."
    # talk:115070001:"Our mother abandoned her brood."
    # talk:115070002:"She did not love us."
    # talk:115070003:"We are her children, what should we do?"
    # talk:115070004:"Must we be sad forever?"
    assert t415006100_x31(text7=115070000, mode3=1)
    """State 2"""
    assert t415006100_x44()
    """State 3"""
    return 0

def t415006100_x51():
    """State 0,1"""
    if not GetEventFlag(4927):
        """State 2,6"""
        assert t415006100_x52()
    elif GetEventFlag(4927) and not GetEventFlag(4928):
        """State 3,7"""
        assert t415006100_x53()
    elif not GetEventFlag(9143) and GetEventFlag(4928):
        """State 4,8"""
        assert t415006100_x54()
    else:
        """State 5,9"""
        assert t415006100_x55()
    """State 10"""
    return 0

def t415006100_x52():
    """State 0,7"""
    # action:24151004:"Purchase"
    AddTalkListData(1, 24151004, -1)
    # action:24151005:"Sell"
    AddTalkListData(10, 24151005, -1)
    """State 1"""
    if GetEventFlag(2045429281) and not GetEventFlag(2045429258):
        """State 2"""
        # action:24151001:"Talk to Moore"
        AddTalkListData(30, 24151001, -1)
    elif GetEventFlag(2048439206) and not GetEventFlag(2045429271) and GetEventFlag(4465):
        """State 3"""
        # action:24151007:"Talk to Moore"
        AddTalkListData(60, 24151007, -1)
    elif GetEventFlag(4959) and not GetEventFlag(2045429268) and not GetEventFlag(2045429281):
        """State 4"""
        # action:24151002:"Talk to Moore"
        AddTalkListData(40, 24151002, -1)
    elif GetEventFlag(2045429309) and not GetEventFlag(2045429273):
        """State 5"""
        # action:24151008:"Talk to Moore"
        AddTalkListData(70, 24151008, -1)
    elif GetEventFlag(2045429276):
        """State 6"""
        # action:24151000:"Talk to Moore"
        AddTalkListData(20, 24151000, -1)
    else:
        """State 10"""
        pass
    """State 9,8"""
    # action:24151006:"Leave"
    AddTalkListData(100, 24151006, -1)
    """State 11"""
    return 0

def t415006100_x53():
    """State 0,1"""
    # action:24151004:"Purchase"
    AddTalkListData(1, 24151004, -1)
    # action:24151005:"Sell"
    AddTalkListData(10, 24151005, -1)
    """State 2"""
    if not GetEventFlag(2045429264) and not GetEventFlag(2045429265):
        """State 11"""
        # action:24151003:"Talk to Moore"
        AddTalkListData(50, 24151003, -1)
    elif GetEventFlag(2045429281) and not GetEventFlag(2045429258):
        """State 3"""
        # action:24151001:"Talk to Moore"
        AddTalkListData(30, 24151001, -1)
    elif GetEventFlag(2048439206) and not GetEventFlag(2045429271) and GetEventFlag(4465):
        """State 4"""
        # action:24151007:"Talk to Moore"
        AddTalkListData(60, 24151007, -1)
    elif GetEventFlag(4959) and not GetEventFlag(2045429268) and not GetEventFlag(2045429281):
        """State 5"""
        # action:24151002:"Talk to Moore"
        AddTalkListData(40, 24151002, -1)
    elif GetEventFlag(2045429309) and not GetEventFlag(2045429273):
        """State 6"""
        # action:24151008:"Talk to Moore"
        AddTalkListData(70, 24151008, -1)
    elif GetEventFlag(2045429276):
        """State 7"""
        # action:24151000:"Talk to Moore"
        AddTalkListData(20, 24151000, -1)
    else:
        """State 10"""
        pass
    """State 9,8"""
    # action:24151006:"Leave"
    AddTalkListData(100, 24151006, -1)
    """State 12"""
    return 0

def t415006100_x54():
    """State 0,1"""
    # action:24151004:"Purchase"
    AddTalkListData(1, 24151004, -1)
    # action:24151005:"Sell"
    AddTalkListData(10, 24151005, -1)
    """State 2"""
    if GetEventFlag(2045429281) and not GetEventFlag(2045429258):
        """State 3"""
        # action:24151001:"Talk to Moore"
        AddTalkListData(30, 24151001, -1)
    elif GetEventFlag(2048439206) and not GetEventFlag(2045429271) and GetEventFlag(4465):
        """State 4"""
        # action:24151007:"Talk to Moore"
        AddTalkListData(60, 24151007, -1)
    elif GetEventFlag(4959) and not GetEventFlag(2045429268) and not GetEventFlag(2045429281):
        """State 5"""
        # action:24151002:"Talk to Moore"
        AddTalkListData(40, 24151002, -1)
    else:
        """State 6"""
        # action:24151009:"Talk to Moore"
        AddTalkListData(80, 24151009, -1)
    """State 8,7"""
    # action:24151006:"Leave"
    AddTalkListData(100, 24151006, -1)
    """State 9"""
    return 0

def t415006100_x55():
    """State 0,1"""
    # action:24151004:"Purchase"
    AddTalkListData(1, 24151004, -1)
    # action:24151005:"Sell"
    AddTalkListData(10, 24151005, -1)
    """State 2"""
    if GetEventFlag(2045429281) and not GetEventFlag(2045429258):
        """State 3"""
        # action:24151001:"Talk to Moore"
        AddTalkListData(30, 24151001, -1)
    elif GetEventFlag(2048439206) and not GetEventFlag(2045429271) and GetEventFlag(4465):
        """State 4"""
        # action:24151007:"Talk to Moore"
        AddTalkListData(60, 24151007, -1)
    elif GetEventFlag(4959) and not GetEventFlag(2045429268) and not GetEventFlag(2045429281):
        """State 5"""
        # action:24151002:"Talk to Moore"
        AddTalkListData(40, 24151002, -1)
    else:
        """State 6"""
        # action:24151010:"Talk to Moore"
        AddTalkListData(90, 24151010, -1)
    """State 8,7"""
    # action:24151006:"Leave"
    AddTalkListData(100, 24151006, -1)
    """State 9"""
    return 0

def t415006100_x56():
    """State 0,1"""
    if not GetEventFlag(4927):
        """State 2,5"""
        assert t415006100_x41()
    else:
        """State 3,7"""
        assert t415006100_x42()
    """State 4,8"""
    assert t415006100_x57()
    """State 6"""
    assert t415006100_x43()
    """State 9"""
    return 0

def t415006100_x57():
    """State 0,1"""
    if not GetEventFlag(4465) or GetEventFlag(4928):
        """State 2,3"""
        SetEventFlag(2045429330, FlagState.On)
        """State 6"""
        if GetEventFlag(2048439217):
            """State 7"""
            SetEventFlag(2045429331, FlagState.On)
        else:
            """State 8"""
            SetEventFlag(2045429331, FlagState.Off)
    else:
        """State 4,5"""
        SetEventFlag(2045429330, FlagState.Off)
        """State 9"""
        SetEventFlag(2045429331, FlagState.Off)
    """State 10"""
    return 0

