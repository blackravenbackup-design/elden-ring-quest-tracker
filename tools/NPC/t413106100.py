# -*- coding: utf-8 -*-
def t413106100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t413106100_x4(flag6=6000, flag7=6001, flag8=6001, val1=5, val2=100, val3=110, val4=12, val5=12, actionbutton1=6000,
                  flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag13=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1)
    Quit()

def t413106100_1001():
    """State 0,2,3"""
    assert t413106100_x33()
    """State 1"""
    EndMachine(1001)
    Quit()

def t413106100_1102():
    """State 0,2,3"""
    t413106100_x34(flag1=2047462701, flag2=2047462182, flag3=2047462700, flag4=2047460180)
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t413106100_1103():
    """State 0,2,3"""
    assert t413106100_x35(flag5=2047462701)
    """State 1"""
    EndMachine(1103)
    Quit()

def t413106100_x0(actionbutton1=6000, flag10=6000, flag14=6000, flag15=6000, flag16=6000, flag17=6000, flag9=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag10) or GetEventFlag(flag14) or GetEventFlag(flag15) or GetEventFlag(flag16) or
                GetEventFlag(flag17))
        """State 4"""
        assert not GetEventFlag(flag9)
        """State 2"""
        if (GetEventFlag(flag9) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag10) and not GetEventFlag(flag14) and not GetEventFlag(flag15)
            and not GetEventFlag(flag16) and not GetEventFlag(flag17))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t413106100_x1():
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

def t413106100_x2(val2=100, val3=110):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t413106100_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t413106100_x1()
    else:
        """State 4,7"""
        call = t413106100_x30()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t413106100_x1()
    """State 9"""
    return 0

def t413106100_x3():
    """State 0,1"""
    assert t413106100_x1()
    """State 2"""
    return 0

def t413106100_x4(flag6=6000, flag7=6001, flag8=6001, val1=5, val2=100, val3=110, val4=12, val5=12, actionbutton1=6000,
                  flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag13=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t413106100_x21(flag6=flag6, flag7=flag7, flag8=flag8, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag9=flag9, flag10=flag10, flag11=flag11,
                              flag12=flag12, flag13=flag13, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t413106100_x20()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t413106100_x5(val1=5, val2=100, val3=110, val4=12, val5=12, actionbutton1=6000, flag9=6000, flag10=6000, flag11=6000,
                  flag12=6000, flag13=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t413106100_x8(actionbutton1=actionbutton1, flag9=flag9, flag10=flag10, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t413106100_x12(val1=val1, z1=z1)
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
        elif GetEventFlag(flag13):
            Goto('L0')
        elif GetEventFlag(flag11) and not GetEventFlag(flag12) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t413106100_x14(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t413106100_x25() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t413106100_x10(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t413106100_x6(val2=100, val3=110):
    """State 0,1"""
    call = t413106100_x16(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t413106100_x2(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t413106100_x7(flag6=6000, val2=100, val3=110):
    """State 0,8"""
    assert t413106100_x32()
    """State 1"""
    if GetEventFlag(flag6):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t413106100_x19()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t413106100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t413106100_x8(actionbutton1=6000, flag9=6000, flag10=6000, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t413106100_x9(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t413106100_x0(actionbutton1=actionbutton1, flag10=flag10, flag14=6000, flag15=6000, flag16=6000,
                flag17=6000, flag9=flag9))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t413106100_x9(machine1=_, val6=_):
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

def t413106100_x10(val2=100, val3=110):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t413106100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t413106100_x11()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t413106100_x26()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t413106100_x11():
    """State 0,1"""
    assert t413106100_x9(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t413106100_x12(val1=5, z1=1):
    """State 0,2"""
    assert t413106100_x22()
    """State 1"""
    call = t413106100_x13()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t413106100_x24()
    """State 4"""
    return 0

def t413106100_x13():
    """State 0,1"""
    assert t413106100_x9(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t413106100_x14(val5=12):
    """State 0,1"""
    call = t413106100_x15()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t413106100_x25()
    """State 3"""
    return 0

def t413106100_x15():
    """State 0,1"""
    assert t413106100_x9(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t413106100_x16(val2=100, val3=110):
    """State 0,5"""
    assert t413106100_x32()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t413106100_x17()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t413106100_x27()
    """Unused"""
    """State 6"""
    return 0

def t413106100_x17():
    """State 0,2"""
    call = t413106100_x9(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t413106100_x18():
    """State 0,1"""
    assert t413106100_x9(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t413106100_x19():
    """State 0,1"""
    assert t413106100_x9(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t413106100_x20():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t413106100_x21(flag6=6000, flag7=6001, flag8=6001, val1=5, val2=100, val3=110, val4=12, val5=12, actionbutton1=6000,
                   flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag13=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t413106100_x5(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag9=flag9, flag10=flag10, flag11=flag11, flag12=flag12, flag13=flag13, z1=z1, z2=z2,
                             z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag6):
            """State 3"""
            Label('L0')
            call = t413106100_x7(flag6=flag6, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag6):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag7) or GetEventFlag(flag8):
            """State 2"""
            call = t413106100_x6(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag6):
                Goto('L0')
            elif not GetEventFlag(flag7) and not GetEventFlag(flag8):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t413106100_x31() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t413106100_x22():
    """State 0,1"""
    assert t413106100_x23()
    """State 2"""
    return 0

def t413106100_x23():
    """State 0,1"""
    assert t413106100_x9(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t413106100_x24():
    """State 0,1"""
    call = t413106100_x9(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t413106100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t413106100_x25():
    """State 0,1"""
    call = t413106100_x9(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t413106100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t413106100_x26():
    """State 0,1"""
    call = t413106100_x9(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t413106100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t413106100_x27():
    """State 0,1"""
    call = t413106100_x9(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t413106100_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t413106100_x28(text1=_, mode3=1):
    """State 0,4"""
    assert t413106100_x29() and CheckSpecificPersonTalkHasEnded(0)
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

def t413106100_x29():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t413106100_x30():
    """State 0,1"""
    assert t413106100_x9(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t413106100_x31():
    """State 0,1"""
    assert t413106100_x1()
    """State 2"""
    return 0

def t413106100_x32():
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

def t413106100_x33():
    """State 0,3"""
    # talk:113011000:"All ye spurned by Grace."
    # talk:113011001:"Kneel evermore. Before the flame of Messmer."
    # talk:113021000:"Queen Marika, behold!"
    # talk:113021001:"I have excised another. Another cancer to thy joy."
    call = t413106100_x37(text1=113011000, text2=113021000)
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    if call.Done() and CheckSpecificPersonTalkHasEnded(0):
        pass
    elif GetDistanceToPlayer() > 100:
        """State 1,2"""
        assert t413106100_x29()
    """State 4"""
    return 0

def t413106100_x34(flag1=2047462701, flag2=2047462182, flag3=2047462700, flag4=2047460180):
    """State 0"""
    while True:
        """State 4"""
        assert not GetEventFlag(flag3)
        """State 5,3"""
        if GetEventFlag(flag1):
            """State 6,8"""
            call = t413106100_x36(flag3=flag3)
            def WhilePaused():
                GiveSpEffectToSelf(9625)
            if call.Done() and CheckSpecificPersonTalkHasEnded(0):
                pass
            elif GetEventFlag(flag2):
                """State 2,9"""
                assert t413106100_x29()
        elif GetEventFlag(flag4):
            """State 7,1"""
            Quit()
    """Unused"""
    """State 10"""
    return 0

def t413106100_x35(flag5=2047462701):
    """State 0,2"""
    assert GetEventFlag(flag5)
    """State 4"""
    # talk:113012000:"Mark my words, graceless heathen."
    # talk:113012001:"Thou shalt not evade the flame of Messmer."
    # talk:113022000:"Ahh, how could this be..."
    # talk:113022001:"Forsake me not..."
    # talk:113022002:"Queen Marika, my grace..."
    call = t413106100_x37(text1=113012000, text2=113022000)
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    if call.Done() and CheckSpecificPersonTalkHasEnded(0):
        pass
    elif GetDistanceToPlayer() > 100:
        """State 1,3"""
        assert t413106100_x29()
    """State 5"""
    return 0

def t413106100_x36(flag3=2047462700):
    """State 0,2"""
    if not GetEventFlag(flag3):
        """State 3,4"""
        SetEventFlag(flag3, FlagState.On)
        """State 5"""
        # talk:113010000:"Those stripped of the Grace of Gold shall all meet death."
        # talk:113010001:"In the embrace of Messmer's flame."
        # talk:113020001:"Thou shalt not evade the flame of Messmer."
        assert t413106100_x37(text1=113010000, text2=113020001)
    else:
        """State 1"""
        pass
    """State 6"""
    return 0

def t413106100_x37(text1=_, text2=_):
    """State 0,1"""
    if not GetEventFlagValue(4861, 4) > 1:
        """State 2,4"""
        assert t413106100_x28(text1=text1, mode3=1)
    else:
        """State 3,5"""
        assert t413106100_x28(text1=text2, mode3=1)
    """State 6"""
    return 0

