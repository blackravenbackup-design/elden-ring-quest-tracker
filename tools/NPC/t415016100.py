# -*- coding: utf-8 -*-
def t415016100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t415016100_x4(flag3=4383, flag4=4381, flag5=4382, val1=5, val2=100, val3=110, val4=100, val5=110, actionbutton1=6000,
                  flag6=6000, flag7=6000, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t415016100_1001():
    """State 0,2,3"""
    assert t415016100_x35()
    """State 1"""
    EndMachine(1001)
    Quit()

def t415016100_1102():
    """State 0,2,3"""
    t415016100_x36()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t415016100_1103():
    """State 0,2,3"""
    assert t415016100_x37()
    """State 1"""
    EndMachine(1103)
    Quit()

def t415016100_x0(actionbutton1=6000, flag7=6000, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag6=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag7) or GetEventFlag(flag11) or GetEventFlag(flag12) or GetEventFlag(flag13) or
                GetEventFlag(flag14))
        """State 4"""
        assert not GetEventFlag(flag6)
        """State 2"""
        if (GetEventFlag(flag6) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag7) and not GetEventFlag(flag11) and not GetEventFlag(flag12)
            and not GetEventFlag(flag13) and not GetEventFlag(flag14))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t415016100_x1():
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

def t415016100_x2(val2=100, val3=110):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t415016100_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t415016100_x1()
    else:
        """State 4,7"""
        call = t415016100_x31()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t415016100_x1()
    """State 9"""
    return 0

def t415016100_x3():
    """State 0,1"""
    assert t415016100_x1()
    """State 2"""
    return 0

def t415016100_x4(flag3=4383, flag4=4381, flag5=4382, val1=5, val2=100, val3=110, val4=100, val5=110, actionbutton1=6000,
                  flag6=6000, flag7=6000, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t415016100_x21(flag3=flag3, flag4=flag4, flag5=flag5, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9,
                              flag10=flag10, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t415016100_x20()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t415016100_x5(val1=5, val2=100, val3=110, val4=100, val5=110, actionbutton1=6000, flag6=6000, flag7=6000, flag8=6000,
                  flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t415016100_x8(actionbutton1=actionbutton1, flag6=flag6, flag7=flag7, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t415016100_x12(val1=val1, z1=z1)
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
        elif GetEventFlag(flag10):
            Goto('L0')
        elif GetEventFlag(flag8) and not GetEventFlag(flag9) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t415016100_x14(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t415016100_x25() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t415016100_x10(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t415016100_x6(val2=100, val3=110):
    """State 0,1"""
    call = t415016100_x16(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t415016100_x2(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t415016100_x7(flag3=4383, val2=100, val3=110):
    """State 0,8"""
    assert t415016100_x33()
    """State 1"""
    if GetEventFlag(flag3):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t415016100_x19()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t415016100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t415016100_x8(actionbutton1=6000, flag6=6000, flag7=6000, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t415016100_x9(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t415016100_x0(actionbutton1=actionbutton1, flag7=flag7, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag6=flag6))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t415016100_x9(machine1=_, val6=_):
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

def t415016100_x10(val2=100, val3=110):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t415016100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t415016100_x11()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t415016100_x26()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t415016100_x11():
    """State 0,1"""
    assert t415016100_x9(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t415016100_x12(val1=5, z1=1):
    """State 0,2"""
    assert t415016100_x22()
    """State 1"""
    call = t415016100_x13()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t415016100_x24()
    """State 4"""
    return 0

def t415016100_x13():
    """State 0,1"""
    assert t415016100_x9(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t415016100_x14(val5=110):
    """State 0,1"""
    call = t415016100_x15()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t415016100_x25()
    """State 3"""
    return 0

def t415016100_x15():
    """State 0,1"""
    assert t415016100_x9(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t415016100_x16(val2=100, val3=110):
    """State 0,5"""
    assert t415016100_x33()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t415016100_x17()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t415016100_x27()
    """Unused"""
    """State 6"""
    return 0

def t415016100_x17():
    """State 0,2"""
    call = t415016100_x9(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t415016100_x18():
    """State 0,1"""
    assert t415016100_x9(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t415016100_x19():
    """State 0,1"""
    assert t415016100_x9(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t415016100_x20():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t415016100_x21(flag3=4383, flag4=4381, flag5=4382, val1=5, val2=100, val3=110, val4=100, val5=110, actionbutton1=6000,
                   flag6=6000, flag7=6000, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t415016100_x5(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag3):
            """State 3"""
            Label('L0')
            call = t415016100_x7(flag3=flag3, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag4) or GetEventFlag(flag5):
            """State 2"""
            call = t415016100_x6(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag3):
                Goto('L0')
            elif not GetEventFlag(flag4) and not GetEventFlag(flag5):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t415016100_x32() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t415016100_x22():
    """State 0,1"""
    assert t415016100_x23()
    """State 2"""
    return 0

def t415016100_x23():
    """State 0,1"""
    assert t415016100_x9(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t415016100_x24():
    """State 0,1"""
    call = t415016100_x9(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t415016100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t415016100_x25():
    """State 0,1"""
    call = t415016100_x9(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t415016100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t415016100_x26():
    """State 0,1"""
    call = t415016100_x9(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t415016100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t415016100_x27():
    """State 0,1"""
    call = t415016100_x9(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t415016100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t415016100_x28(text1=115040000, flag2=2045429259, mode4=1):
    """State 0,5"""
    assert t415016100_x30() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag2, FlagState.On)
    """State 1"""
    # talk:115040000:"You hurt one of the forager brood."
    # talk:115040001:"This thing, cannot be forgiven."
    TalkToPlayer(text1, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t415016100_x29(text2=_, mode3=1):
    """State 0,4"""
    assert t415016100_x30() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 1)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t415016100_x30():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t415016100_x31():
    """State 0,1"""
    assert t415016100_x9(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t415016100_x32():
    """State 0,1"""
    assert t415016100_x1()
    """State 2"""
    return 0

def t415016100_x33():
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

def t415016100_x34(flag1=2045429277, flag2=2045429259, text1=115040000):
    """State 0,1"""
    assert GetEventFlag(flag1)
    """State 4"""
    if not GetEventFlag(flag2):
        """State 2,6"""
        assert t415016100_x28(text1=text1, flag2=flag2, mode4=1)
    else:
        """State 5"""
        pass
    """State 3"""
    Quit()
    """Unused"""
    """State 7"""
    return 0

def t415016100_x35():
    """State 0,1"""
    # talk:115140000:"You are no friend."
    # talk:115140001:"A tragedy, this is."
    assert t415016100_x29(text2=115140000, mode3=1)
    """State 2"""
    return 0

def t415016100_x36():
    """State 0,1"""
    # talk:115040000:"You hurt one of the forager brood."
    # talk:115040001:"This thing, cannot be forgiven."
    t415016100_x34(flag1=2045429277, flag2=2045429259, text1=115040000)
    Quit()
    """Unused"""
    """State 2"""
    return 0

def t415016100_x37():
    """State 0,5"""
    if not GetEventFlag(2045429318):
        """State 4"""
        SetEventFlag(2045429318, FlagState.On)
        """State 1"""
        if not GetEventFlag(4927):
            """State 2,7"""
            # talk:115141000:"You hurt...forager brood."
            # talk:115141001:"Please, no more."
            assert t415016100_x29(text2=115141000, mode3=1)
        else:
            """State 3,8"""
            # talk:115142000:"Sad, forever?"
            # talk:115142001:"Brood always bad?"
            assert t415016100_x29(text2=115142000, mode3=1)
    else:
        """State 6"""
        pass
    """State 9"""
    return 0

