# -*- coding: utf-8 -*-
def t302051000_1():
    """State 0,1"""
    SetUpdateDistance(40)
    """State 2"""
    # actionbutton:6000:"Talk"
    t302051000_x6(flag7=3263, flag8=3261, flag9=3262, val1=5, val2=10, val3=12, val4=35, val5=35, actionbutton2=6000,
                  flag10=6000, flag11=6001, flag12=6000, flag13=6001, flag14=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1)
    Quit()

def t302051000_1000():
    """State 0,2,3"""
    assert t302051000_x39()
    """State 1"""
    EndMachine(1000)
    Quit()

def t302051000_1001():
    """State 0,2,3"""
    assert t302051000_x40()
    """State 1"""
    EndMachine(1001)
    Quit()

def t302051000_1101():
    """State 0,2,3"""
    assert t302051000_x41()
    """State 1"""
    EndMachine(1101)
    Quit()

def t302051000_1102():
    """State 0,2,3"""
    t302051000_x42()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t302051000_1103():
    """State 0,2,3"""
    assert t302051000_x43()
    """State 1"""
    EndMachine(1103)
    Quit()

def t302051000_2000():
    """State 0"""
    while True:
        """State 2,3"""
        # actionbutton:6000:"Talk"
        call = t302051000_x44(actionbutton1=6000, flag1=6001, flag2=6000, flag3=6000, flag4=6000, flag5=6000, flag6=6000)
        if call.Done():
            break
        elif GetDistanceToPlayer() > 35:
            pass
    """State 1"""
    EndMachine(2000)
    Quit()

def t302051000_x0(actionbutton1=6000, flag1=6001, flag2=6000, flag3=6000, flag4=6000, flag5=6000, flag6=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert GetEventFlag(flag1) or GetEventFlag(flag2) or GetEventFlag(flag3) or GetEventFlag(flag4) or GetEventFlag(flag5)
        """State 4"""
        assert not GetEventFlag(flag6)
        """State 2"""
        if (GetEventFlag(flag6) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag1) and not GetEventFlag(flag2) and not GetEventFlag(flag3)
            and not GetEventFlag(flag4) and not GetEventFlag(flag5))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t302051000_x1():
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

def t302051000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t302051000_x3(lot1=100500):
    """State 0,1"""
    # lot:100500:Grace Mimic
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t302051000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t302051000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t302051000_x1()
    else:
        """State 4,7"""
        call = t302051000_x36()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t302051000_x1()
    """State 9"""
    return 0

def t302051000_x5():
    """State 0,1"""
    assert t302051000_x1()
    """State 2"""
    return 0

def t302051000_x6(flag7=3263, flag8=3261, flag9=3262, val1=5, val2=10, val3=12, val4=35, val5=35, actionbutton2=6000,
                  flag10=6000, flag11=6001, flag12=6000, flag13=6001, flag14=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t302051000_x23(flag7=flag7, flag8=flag8, flag9=flag9, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton2=actionbutton2, flag10=flag10, flag11=flag11, flag12=flag12,
                              flag13=flag13, flag14=flag14, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t302051000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t302051000_x7(val1=5, val2=10, val3=12, val4=35, val5=35, actionbutton2=6000, flag10=6000, flag11=6001, flag12=6000,
                  flag13=6001, flag14=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t302051000_x10(actionbutton2=actionbutton2, flag10=flag10, flag11=flag11, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t302051000_x14(val1=val1, z1=z1)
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
        elif GetEventFlag(flag14):
            Goto('L0')
        elif GetEventFlag(flag12) and not GetEventFlag(flag13) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t302051000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t302051000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t302051000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t302051000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t302051000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t302051000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t302051000_x9(flag7=3263, val2=10, val3=12):
    """State 0,8"""
    assert t302051000_x38()
    """State 1"""
    if GetEventFlag(flag7):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t302051000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t302051000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t302051000_x10(actionbutton2=6000, flag10=6000, flag11=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t302051000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t302051000_x0(actionbutton1=actionbutton2, flag1=flag11, flag2=6000, flag3=6000, flag4=6000, flag5=6000,
                flag6=flag10))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t302051000_x11(machine1=_, val6=_):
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

def t302051000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t302051000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t302051000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t302051000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t302051000_x13():
    """State 0,1"""
    assert t302051000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t302051000_x14(val1=5, z1=1):
    """State 0,2"""
    assert t302051000_x24()
    """State 1"""
    call = t302051000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t302051000_x26()
    """State 4"""
    return 0

def t302051000_x15():
    """State 0,1"""
    assert t302051000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t302051000_x16(val5=35):
    """State 0,1"""
    call = t302051000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t302051000_x27()
    """State 3"""
    return 0

def t302051000_x17():
    """State 0,1"""
    assert t302051000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t302051000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t302051000_x38()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t302051000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t302051000_x29()
    """Unused"""
    """State 6"""
    return 0

def t302051000_x19():
    """State 0,2"""
    call = t302051000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t302051000_x20():
    """State 0,1"""
    assert t302051000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t302051000_x21():
    """State 0,1"""
    assert t302051000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t302051000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t302051000_x23(flag7=3263, flag8=3261, flag9=3262, val1=5, val2=10, val3=12, val4=35, val5=35, actionbutton2=6000,
                   flag10=6000, flag11=6001, flag12=6000, flag13=6001, flag14=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t302051000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton2=actionbutton2,
                             flag10=flag10, flag11=flag11, flag12=flag12, flag13=flag13, flag14=flag14, z1=z1,
                             z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag7):
            """State 3"""
            Label('L0')
            call = t302051000_x9(flag7=flag7, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag7):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag8) or GetEventFlag(flag9):
            """State 2"""
            call = t302051000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag7):
                Goto('L0')
            elif not GetEventFlag(flag8) and not GetEventFlag(flag9):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t302051000_x37() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t302051000_x24():
    """State 0,1"""
    assert t302051000_x25()
    """State 2"""
    return 0

def t302051000_x25():
    """State 0,1"""
    assert t302051000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t302051000_x26():
    """State 0,1"""
    call = t302051000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t302051000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t302051000_x27():
    """State 0,1"""
    call = t302051000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t302051000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t302051000_x28():
    """State 0,1"""
    call = t302051000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t302051000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t302051000_x29():
    """State 0,1"""
    call = t302051000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t302051000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t302051000_x30(text5=_, flag17=_, mode7=1):
    """State 0,5"""
    assert t302051000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag17, FlagState.On)
    """State 1"""
    TalkToPlayer(text5, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode7 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t302051000_x31(text4=_, flag16=_, mode6=1):
    """State 0,5"""
    assert t302051000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag16, FlagState.On)
    """State 6"""
    return 0

def t302051000_x32(text3=_, mode5=1):
    """State 0,4"""
    assert t302051000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode5 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t302051000_x33(text2=_, flag15=_, mode4=1):
    """State 0,5"""
    assert t302051000_x35() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag15, FlagState.On)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t302051000_x34(text1=_, mode3=1):
    """State 0,4"""
    assert t302051000_x35() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t302051000_x35():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t302051000_x36():
    """State 0,1"""
    assert t302051000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t302051000_x37():
    """State 0,1"""
    assert t302051000_x1()
    """State 2"""
    return 0

def t302051000_x38():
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

def t302051000_x39():
    """State 0,7"""
    SetEventFlag(10009549, FlagState.On)
    """State 8"""
    if not GetEventFlag(3270):
        """State 6"""
        if not GetEventFlag(3269):
            """State 1"""
            if GetEventFlag(10009514):
                """State 5"""
                SetEventFlag(10009397, FlagState.On)
                """State 2"""
                if not GetEventFlag(10009356):
                    """State 9"""
                    assert t302051000_x45()
                else:
                    """State 11"""
                    assert t302051000_x46()
            else:
                """State 4"""
                SetEventFlag(10009389, FlagState.On)
                """State 3"""
                if not GetEventFlag(10009512):
                    """State 10"""
                    assert t302051000_x47()
                else:
                    """State 12"""
                    assert t302051000_x48()
        else:
            """State 13"""
            def WhilePaused():
                RequestAnimation(20035, -1)
            assert t302051000_x53()
    else:
        """State 14"""
        assert t302051000_x55()
    """State 15"""
    return 0

def t302051000_x40():
    """State 0,1"""
    if not GetEventFlag(3269):
        """State 2"""
        # talk:30280301:"Oh, don't worry, I've got big plans for what's left of you..."
        assert t302051000_x34(text1=30280301, mode3=1)
    else:
        """State 3"""
        # talk:30280400:"Hah! Do you feel it?"
        # talk:30280401:"Do you feel my bloody wrath?"
        assert t302051000_x34(text1=30280400, mode3=1)
    """State 4"""
    return 0

def t302051000_x41():
    """State 0,1"""
    RemoveMyAggro()
    """State 2"""
    if not GetEventFlag(10002767):
        """State 4"""
        # talk:30280000:"Ouch!"
        assert t302051000_x33(text2=30280000, flag15=10002767, mode4=1)
    elif not GetEventFlag(10002723):
        """State 5"""
        # talk:30280100:"Oi, what're you doing?"
        # talk:30280101:"Stop that!"
        assert t302051000_x33(text2=30280100, flag15=10002723, mode4=1)
    else:
        """State 3"""
        pass
    """State 6"""
    return 0

def t302051000_x42():
    """State 0,2"""
    if not GetEventFlag(10009398):
        """State 3,6"""
        # talk:30280200:"Blast, what's it to you!"
        # talk:30280201:"Step back, you wretched Tarnished!"
        assert t302051000_x33(text2=30280200, flag15=10009398, mode4=1)
    elif not GetEventFlag(10002730):
        """State 4"""
        pass
    else:
        """State 5"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 7"""
    return 0

def t302051000_x43():
    """State 0,1"""
    if not GetEventFlag(3269):
        """State 2"""
        # talk:30280500:"Damn it all. Why is it always me..."
        # talk:30280501:"What did I do to deserve..."
        assert t302051000_x34(text1=30280500, mode3=1)
    else:
        """State 3"""
        # talk:30280600:"But...I'm free..."
        # talk:30280601:"I can do...what I like..."
        assert t302051000_x34(text1=30280600, mode3=1)
    """State 4"""
    return 0

def t302051000_x44(actionbutton1=6000, flag1=6001, flag2=6000, flag3=6000, flag4=6000, flag5=6000, flag6=6000):
    """State 0"""
    while True:
        """State 1"""
        call = t302051000_x0(actionbutton1=actionbutton1, flag1=flag1, flag2=flag2, flag3=flag3, flag4=flag4, flag5=flag5,
                             flag6=flag6)
        if call.Done():
            break
        elif GetEventFlag(10002769) and not GetEventFlag(10009351) and GetEventFlag(10009514) and not GetEventFlag(10009356):
            """State 2"""
            assert t302051000_x50()
        elif (GetEventFlag(10002721) and not GetEventFlag(10009351) and GetEventFlag(10009514) and not GetEventFlag(10002722)
              and not GetEventFlag(10009356)):
            """State 3"""
            assert t302051000_x51()
        elif GetEventFlag(10009500) and not GetEventFlag(10009501) and GetEventFlag(10009514):
            """State 5"""
            assert t302051000_x52()
        elif GetEventFlag(10009370) and not GetEventFlag(10009371) and GetEventFlag(10009512):
            """State 4"""
            assert t302051000_x49()
        elif (GetEventFlag(3269) and not GetEventFlag(10009399) and not GetEventFlag(10002768) and GetDistanceToPlayer()
              < 20):
            """State 6"""
            assert t302051000_x54()
    """State 7"""
    return 0

def t302051000_x45():
    """State 0,1"""
    if not GetEventFlag(10009355) and not GetEventFlag(10009354):
        """State 8"""
        if not GetEventFlag(10009351):
            """State 2"""
            SetEventFlag(10009397, FlagState.On)
            """State 28"""
            # talk:30200200:"You're Tarnished, aren't you?"
            # talk:30200201:"I would advise against taking the main gate into the castle."
            # talk:30200202:"It's tightly guarded by hardened old hands."
            # talk:30200203:"Try the opening right here."
            # talk:30200204:"The guards don't know about it."
            # talk:30200205:"You'll breach the castle undetected."
            assert t302051000_x31(text4=30200200, flag16=10009351, mode6=1)
            """State 3"""
            ClearTalkListData()
            ClearPreviousMenuSelection()
            """State 4"""
            # action:23021001:"Very well"
            AddTalkListData(1, 23021001, -1)
            # action:23021000:"No, I'll use the main gate"
            AddTalkListData(2, 23021000, -1)
            """State 5"""
            OpenConversationChoicesMenu(0)
            assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 6"""
            if GetTalkListEntryResult() == 1:
                """State 13"""
                SetEventFlag(10002731, FlagState.Off)
                """State 17"""
                SetEventFlag(10002724, FlagState.On)
                """State 24"""
                # talk:30200300:"Yes, that's the spirit."
                # talk:30200301:"...You're just the kind of Tarnished that I like."
                # talk:30200302:"I pray for your success."
                assert t302051000_x32(text3=30200300, mode5=1)
            elif GetTalkListEntryResult() == 2:
                """State 7"""
                SetEventFlag(10002731, FlagState.On)
                """State 18"""
                SetEventFlag(10002724, FlagState.Off)
                """State 23"""
                # talk:30200400:"Fair enough, you certainly don't have to trust me."
                # talk:30200401:"Well, If you must go through the gates, I'll signal them to open."
                # talk:30200402:"But of course, I'd advise against it."
                assert t302051000_x32(text3=30200400, mode5=1)
            else:
                """State 14"""
                pass
        else:
            """State 16"""
            if not GetEventFlag(10009502):
                """State 29"""
                # talk:30200500:"Use that opening to breach the castle."
                # talk:30200501:"The guards haven't a clue about it."
                # talk:30200502:"You'll slip right inside undetected."
                assert t302051000_x31(text4=30200500, flag16=10009352, mode6=1)
            else:
                """State 30"""
                # talk:30200800:"...You're just the kind of Tarnished that I like."
                # talk:30200801:"I pray for your success."
                assert t302051000_x32(text3=30200800, mode5=1)
            """State 9"""
            ClearTalkListData()
            ClearPreviousMenuSelection()
            """State 10"""
            # action:23021001:"Very well"
            AddTalkListDataIf(not GetEventFlag(10009502), 1, 23021001, -1)
            # action:23021000:"No, I'll use the main gate"
            AddTalkListDataIf(not GetEventFlag(10009502), 2, 23021000, -1)
            # action:20000009:"Leave"
            AddTalkListDataIf(GetEventFlag(10009502), 99, 20000009, -1)
            # action:23021002:"I want to use the main gate"
            AddTalkListDataIf(GetEventFlag(10009502), 2, 23021002, -1)
            """State 11"""
            OpenConversationChoicesMenu(0)
            assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 12"""
            if GetTalkListEntryResult() == 1:
                """State 19"""
                SetEventFlag(10002731, FlagState.Off)
                """State 20"""
                SetEventFlag(10002724, FlagState.On)
                """State 26"""
                # talk:30200300:"Yes, that's the spirit."
                # talk:30200301:"...You're just the kind of Tarnished that I like."
                # talk:30200302:"I pray for your success."
                assert t302051000_x32(text3=30200300, mode5=1)
            elif GetTalkListEntryResult() == 2:
                """State 21"""
                SetEventFlag(10002731, FlagState.On)
                """State 22"""
                SetEventFlag(10002724, FlagState.Off)
                """State 25"""
                # talk:30200600:"Of course. I understand."
                # talk:30200601:"When you approach the gates, I'll signal them to open."
                # talk:30200602:"It's only your neck on the line, after all."
                assert t302051000_x32(text3=30200600, mode5=1)
            else:
                """State 15"""
                pass
    else:
        """State 27"""
        # talk:30200900:"The gates are open. Do as you like."
        # talk:30200901:"It's only your neck on the line, after all."
        assert t302051000_x30(text5=30200900, flag17=10009352, mode7=1)
    """State 31"""
    return 0

def t302051000_x46():
    """State 0,1"""
    if not GetEventFlag(10009353):
        """State 13"""
        # talk:30204000:"Oh, hello... Glad to see you safe."
        # talk:30204001:"I've come into some fine goods."
        # talk:30204002:"Only, it turns out I can't use a one of them."
        # talk:30204003:"Perhaps you'd like to take them off my hands?"
        assert t302051000_x31(text4=30204000, flag16=10009353, mode6=1)
    else:
        """State 11"""
        # talk:30204100:"Oh, hello, anything you'd care to purchase?"
        assert t302051000_x32(text3=30204100, mode5=1)
    """State 2"""
    ClearTalkListData()
    ClearTalkActionState()
    """State 3"""
    # action:20000010:"Purchase"
    AddTalkListData(1, 20000010, -1)
    # action:23021002:"I want to use the main gate"
    AddTalkListDataIf(not GetEventFlag(10009355), 2, 23021002, -1)
    # action:20000009:"Leave"
    AddTalkListData(3, 20000009, -1)
    while True:
        """State 4"""
        ShowShopMessage(TalkOptionsType.Old)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 7"""
            OpenRegularShop(100000, 100024)
            RecordPlayLog(5)
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            continue
        elif GetTalkListEntryResult() == 2:
            """State 6"""
            SetEventFlag(10002731, FlagState.On)
            """State 10"""
            # talk:30200600:"Of course. I understand."
            # talk:30200601:"When you approach the gates, I'll signal them to open."
            # talk:30200602:"It's only your neck on the line, after all."
            assert t302051000_x32(text3=30200600, mode5=1)
        else:
            """State 8,9"""
            if not DidYouDoSomethingInTheMenu(0):
                pass
            else:
                """State 12"""
                # talk:30204500:"Fare thee well."
                # talk:30204501:"I pray for your success."
                assert t302051000_x32(text3=30204500, mode5=1)
        """State 14"""
        return 0

def t302051000_x47():
    """State 0,1"""
    if not GetEventFlag(10009360):
        """State 7"""
        # talk:30202000:"Oh, oh, you..."
        # talk:30202001:"Oh, great, I'm glad you're here."
        # talk:30202002:"Just a small reward, I was saving it for you."
        # talk:30202003:"Please, it's all yours."
        assert t302051000_x32(text3=30202000, mode5=1)
        """State 2"""
        RequestAnimation(20014, -1)
        assert GetCurrentStateElapsedTime() > 1.5
        """State 3"""
        SetEventFlag(10009360, FlagState.On)
        """State 8"""
        # lot:100500:Grace Mimic
        assert t302051000_x3(lot1=100500) and not IsMenuOpen(MenuType.Bonfire)
    elif not GetEventFlag(10009368):
        """State 6"""
        # talk:30202100:"Good, now let's be on our way, shall we?"
        # talk:30202101:"Wouldn't want the guards to spot you."
        assert t302051000_x32(text3=30202100, mode5=1)
        """State 4"""
        SetEventFlag(10009368, FlagState.On)
    else:
        """State 5"""
        # talk:30202200:"Hop along, will you?"
        # talk:30202201:"What'll happen if the guards catch you strutting about?"
        assert t302051000_x32(text3=30202200, mode5=1)
    """State 9"""
    return 0

def t302051000_x48():
    """State 0,1"""
    if not GetEventFlag(10009362):
        """State 2"""
        SetEventFlag(10009356, FlagState.On)
        """State 4"""
        # talk:30202600:"Oh, you..."
        # talk:30202601:"For god's sake, don't scare me like that!"
        # talk:30202602:"..."
        # talk:30202603:"What, oh, just clearing out some corpses."
        # talk:30202604:"Can't just leave them about, you know, they'll start to pong, eh."
        assert t302051000_x31(text4=30202600, flag16=10009362, mode6=1)
    else:
        """State 3"""
        # talk:30202700:"Oh, hello. No, don't you mind me for a minute."
        # talk:30202701:"It's my job to keep the grounds clean."
        assert t302051000_x32(text3=30202700, mode5=1)
    """State 5"""
    return 0

def t302051000_x49():
    """State 0,2"""
    if not GetEventFlag(10009373):
        """State 1"""
        SetEventFlag(10009373, FlagState.On)
        """State 4"""
        # talk:30202500:"Rubbish..."
        # talk:30202501:"Another one...another one all skin and bones."
        # talk:30202502:"...Worse than a petty squire..."
        # talk:30202503:"...Ahh, not a muscle on this one either..."
        assert t302051000_x33(text2=30202500, flag15=10009371, mode4=1)
    else:
        """State 3"""
        SetEventFlag(10009371, FlagState.On)
    """State 5"""
    return 0

def t302051000_x50():
    """State 0,2"""
    SetEventFlag(10009397, FlagState.On)
    """State 1"""
    SetEventFlag(10002769, FlagState.Off)
    """State 3"""
    # talk:30200100:"You there."
    # talk:30200101:"Come over here, would you?"
    assert t302051000_x33(text2=30200100, flag15=10002720, mode4=1) or GetEventFlag(10009351)
    """State 4"""
    return 0

def t302051000_x51():
    """State 0,5"""
    SetEventFlag(10009397, FlagState.On)
    """State 4"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 2,6"""
        # talk:30200100:"You there."
        # talk:30200101:"Come over here, would you?"
        assert t302051000_x33(text2=30200100, flag15=10002722, mode4=1)
    else:
        """State 3,1"""
        SetEventFlag(10002722, FlagState.On)
    """State 7"""
    return 0

def t302051000_x52():
    """State 0,2"""
    if not GetEventFlag(10009355):
        """State 3"""
        SetEventFlag(10009355, FlagState.On)
        """State 4"""
        SetEventFlag(10009378, FlagState.On)
        assert GetCurrentStateElapsedTime() > 1.8
        """State 5"""
        # talk:30200700:"The gates! Open the gates!"
        assert t302051000_x33(text2=30200700, flag15=10009501, mode4=1)
    else:
        """State 1"""
        SetEventFlag(10009369, FlagState.On)
    """State 6"""
    return 0

def t302051000_x53():
    """State 0,1"""
    if not GetEventFlag(10009399):
        """State 8"""
        # talk:30205100:"Oh...hello there."
        # talk:30205101:"This weasel was... Godrick was always looking down on me."
        # talk:30205102:"He got what he bloody deserved, thanks to you."
        # talk:30205103:"I tell you though, what goes around comes around."
        # talk:30205104:"He had an ugly heart, an uglier countenance, and met the ugliest of ends, eh."
        # talk:30205105:"He he he he he..."
        assert t302051000_x30(text5=30205100, flag17=10009399, mode7=1)
    else:
        """State 9"""
        # talk:30205200:"Now, I suppose I'm free."
        # talk:30205201:"I can do whatever takes my fancy..."
        # talk:30205202:"Can't I, mate?"
        assert t302051000_x32(text3=30205200, mode5=1)
    """State 2"""
    ClearTalkListData()
    ClearTalkActionState()
    """State 3"""
    # action:20000010:"Purchase"
    AddTalkListData(1, 20000010, -1)
    # action:20000009:"Leave"
    AddTalkListData(3, 20000009, -1)
    while True:
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6"""
            OpenRegularShop(100000, 100024)
            RecordPlayLog(5)
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        else:
            """State 7,10"""
            return 0

def t302051000_x54():
    """State 0,1"""
    # talk:30205000:"What a pathetic excuse for a Lord you were. Craven to the bone."
    # talk:30205001:"Pushing me about like that. And after all that grafting? Where did that get you?"
    # talk:30205002:"Look down, on me, would you?"
    # talk:30205003:"Godrick? You filthy slug."
    # talk:30205004:"Feel it! Feel it! Feel my bloody wrath!"
    assert t302051000_x33(text2=30205000, flag15=10002768, mode4=1)
    """State 2"""
    return 0

def t302051000_x55():
    """State 0,1"""
    if not GetEventFlag(10009516):
        """State 8"""
        # talk:30207000:"Ah, you, is it?"
        # talk:30207001:"Haven't seen your mug in quite some time."
        # talk:30207002:"As you can see, I'm the new Lady's attendant."
        # talk:30207003:"Freedom? Wasn't worth squat."
        # talk:30207004:"B-besides, I like it 'round 'ere..."
        # talk:30207005:"Lady Nepheli's still fair of heart and countenance..."
        assert t302051000_x31(text4=30207000, flag16=10009516, mode6=1)
    elif not GetEventFlag(10009517):
        """State 10"""
        # talk:30207100:"Still, I have the Lady's trust."
        # talk:30207101:"...So I can loot all the corpses I like."
        # talk:30207102:"I'll let you take a look at the goods, if you fancy."
        assert t302051000_x31(text4=30207100, flag16=10009517, mode6=1)
        """State 2"""
        Label('L0')
        ClearTalkListData()
        ClearTalkActionState()
        """State 3"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000009:"Leave"
        AddTalkListData(3, 20000009, -1)
        while True:
            """State 4"""
            ShowShopMessage(TalkOptionsType.Regular)
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 5"""
            if GetTalkListEntryResult() == 1:
                """State 6"""
                OpenRegularShop(100000, 100024)
                RecordPlayLog(5)
                assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            else:
                """State 7"""
                break
    else:
        """State 9"""
        # talk:30207200:"Ah, back again, are we? Curious one, you are."
        # talk:30207201:"Well then, what are you after?"
        assert t302051000_x32(text3=30207200, mode5=1)
        Goto('L0')
    """State 11"""
    return 0

