# -*- coding: utf-8 -*-
def t414132100_1():
    """State 0,2"""
    t414132100_x33()
    Quit()
    """Unused"""
    """State 1"""
    # actionbutton:6000:"Talk"
    t414132100_x4(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t414132100_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert GetEventFlag(flag5) or GetEventFlag(flag9) or GetEventFlag(flag10) or GetEventFlag(flag11) or GetEventFlag(flag12)
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag9) and not GetEventFlag(flag10)
            and not GetEventFlag(flag11) and not GetEventFlag(flag12))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t414132100_x1():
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

def t414132100_x2(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t414132100_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t414132100_x1()
    else:
        """State 4,7"""
        call = t414132100_x30()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t414132100_x1()
    """State 9"""
    return 0

def t414132100_x3():
    """State 0,1"""
    assert t414132100_x1()
    """State 2"""
    return 0

def t414132100_x4(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t414132100_x21(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t414132100_x20()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t414132100_x5(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t414132100_x8(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t414132100_x12(val1=val1, z1=z1)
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
            call = t414132100_x14(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t414132100_x25() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t414132100_x10(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t414132100_x6(val2=10, val3=12):
    """State 0,1"""
    call = t414132100_x16(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t414132100_x2(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t414132100_x7(flag1=6000, val2=10, val3=12):
    """State 0,8"""
    assert t414132100_x32()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t414132100_x19()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t414132100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t414132100_x8(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t414132100_x9(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t414132100_x0(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t414132100_x9(machine1=_, val6=_):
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

def t414132100_x10(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t414132100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t414132100_x11()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t414132100_x26()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t414132100_x11():
    """State 0,1"""
    assert t414132100_x9(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t414132100_x12(val1=5, z1=1):
    """State 0,2"""
    assert t414132100_x22()
    """State 1"""
    call = t414132100_x13()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t414132100_x24()
    """State 4"""
    return 0

def t414132100_x13():
    """State 0,1"""
    assert t414132100_x9(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t414132100_x14(val5=12):
    """State 0,1"""
    call = t414132100_x15()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t414132100_x25()
    """State 3"""
    return 0

def t414132100_x15():
    """State 0,1"""
    assert t414132100_x9(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t414132100_x16(val2=10, val3=12):
    """State 0,5"""
    assert t414132100_x32()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t414132100_x17()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t414132100_x27()
    """Unused"""
    """State 6"""
    return 0

def t414132100_x17():
    """State 0,2"""
    call = t414132100_x9(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t414132100_x18():
    """State 0,1"""
    assert t414132100_x9(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t414132100_x19():
    """State 0,1"""
    assert t414132100_x9(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t414132100_x20():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t414132100_x21(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t414132100_x5(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t414132100_x7(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t414132100_x6(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t414132100_x31() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t414132100_x22():
    """State 0,1"""
    assert t414132100_x23()
    """State 2"""
    return 0

def t414132100_x23():
    """State 0,1"""
    assert t414132100_x9(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t414132100_x24():
    """State 0,1"""
    call = t414132100_x9(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t414132100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t414132100_x25():
    """State 0,1"""
    call = t414132100_x9(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t414132100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t414132100_x26():
    """State 0,1"""
    call = t414132100_x9(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t414132100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t414132100_x27():
    """State 0,1"""
    call = t414132100_x9(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t414132100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t414132100_x28(text1=_, mode3=1):
    """State 0,4"""
    assert t414132100_x29() and CheckSpecificPersonTalkHasEnded(0)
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

def t414132100_x29():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t414132100_x30():
    """State 0,1"""
    assert t414132100_x9(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t414132100_x31():
    """State 0,1"""
    assert t414132100_x1()
    """State 2"""
    return 0

def t414132100_x32():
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

def t414132100_x33():
    """State 0,1"""
    SetUpdateDistance(100)
    """State 15"""
    call = t414132100_x34()
    if call.Done():
        """State 7"""
        SetEventFlag(21002740, FlagState.On)
        assert GetCurrentStateElapsedFrames() > 1
        while True:
            """State 4"""
            if GetEventFlag(21002746):
                """State 6"""
                Label('L0')
                if CheckSpecificPersonTalkHasEnded(1) and GetCurrentStateElapsedFrames() > 1:
                    """State 12"""
                    # talk:114123000:"Apologies..."
                    # talk:114123001:"O Mother, wife, and...chil..."
                    assert t414132100_x28(text1=114123000, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
                elif not CheckSpecificPersonTalkHasEnded(1) and GetCurrentStateElapsedFrames() > 1:
                    """State 11"""
                    pass
                """State 10"""
                SetEventFlag(21002743, FlagState.On)
                Goto('L2')
            elif GetEventFlag(21002745):
                break
            elif GetEventFlag(21002744) and not GetEventFlag(21002741):
                """State 3"""
                assert CheckSpecificPersonTalkHasEnded(1) and GetCurrentStateElapsedFrames() > 1
                """State 14"""
                # talk:114121000:"So, your mongrel blood shows through at last."
                # talk:114121001:"I was a fool to expect more of you."
                # talk:114121002:"Small wonder Miquella employed his spells."
                call = t414132100_x28(text1=114121000, mode3=1)
                if call.Done() and CheckSpecificPersonTalkHasEnded(0):
                    pass
                elif GetEventFlag(21002745) or GetEventFlag(21002746):
                    """State 9"""
                    pass
                """State 8"""
                SetEventFlag(21002741, FlagState.On)
        """State 5"""
        Label('L1')
        assert CheckSpecificPersonTalkHasEnded(1) and GetCurrentStateElapsedFrames() > 1
        """State 13"""
        # talk:114122000:"Do not interfere—this is my revenge."
        assert t414132100_x28(text1=114122000, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
    elif GetEventFlag(21002746) and not IsCharacterDisabled():
        Goto('L0')
    elif GetEventFlag(21002745) and not IsCharacterDisabled():
        Goto('L1')
    """State 2"""
    Label('L2')
    Quit()
    """Unused"""
    """State 16"""
    return 0

def t414132100_x34():
    """State 0,1"""
    assert GetEventFlag(21002720) and not IsCharacterDisabled()
    """State 2"""
    # talk:114120000:"In the end, I knew this day would come."
    # talk:114120001:"The nature of your kind, I am certain, will always show itself, given time."
    # talk:114120002:"Interfere not with my business, zealot."
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    assert t414132100_x28(text1=114120000, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    return 0

