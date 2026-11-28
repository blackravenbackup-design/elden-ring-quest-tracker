# -*- coding: utf-8 -*-
def t307306000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t307306000_x8(flag1=3563, flag2=3561, flag3=3562, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t307306000_1000():
    """State 0,2,3"""
    assert t307306000_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t307306000_2000():
    """State 0,2,3"""
    assert t307306000_x1()
    """State 1"""
    EndMachine(2000)
    Quit()

def t307306000_x0():
    """State 0,1"""
    if GetEventFlag(3566):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t307306000_x2()
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t307306000_x1():
    """State 0,1"""
    while True:
        """State 2"""
        # actionbutton:6000:"Talk"
        call = t307306000_x3(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                             flag4=6000)
        if call.Done():
            break
        elif GetEventFlag(1034509305) and not GetEventFlag(1034509306) and GetDistanceToPlayer() > 7:
            """State 3"""
            # talk:30700200:"I reside...in another tower, close by."
            # talk:30700201:"Come and pay me a visit..."
            # talk:30700202:"Should you wish to be of actual service to Mistress Ranni."
            # talk:30700203:"If it were up to me, I wouldn't waste my time on the likes of you."
            # talk:30700204:"But who am I to stand against the wishes of my Lady?"
            assert t307306000_x33(text1=30700200, flag9=1034509306, mode3=1)
            """State 4"""
            # actionbutton:6000:"Talk"
            call = t307306000_x3(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                                 flag4=6000)
            def WhilePaused():
                GiveSpEffectToSelfIf(not CheckSpecificPersonTalkHasEnded(0), 9625)
            if call.Done():
                break
            elif CheckSpecificPersonTalkHasEnded(0):
                pass
            elif GetDistanceToPlayer() > 15:
                """State 5"""
                assert t307306000_x37()
    """State 6"""
    return 0

def t307306000_x2():
    """State 0,1"""
    if GetEventFlag(1034509305):
        """State 3"""
        # talk:30700200:"I reside...in another tower, close by."
        # talk:30700201:"Come and pay me a visit..."
        # talk:30700202:"Should you wish to be of actual service to Mistress Ranni."
        # talk:30700203:"If it were up to me, I wouldn't waste my time on the likes of you."
        # talk:30700204:"But who am I to stand against the wishes of my Lady?"
        assert t307306000_x32(text2=30700200, flag10=1034509306, mode4=1)
    else:
        """State 2"""
        # talk:30700100:"I see... You must be Ranni's new hireling."
        # talk:30700101:"Yes, yes, I've heard all about you."
        # talk:30700102:"I am Seluvis, preceptor in the sorcerous arts."
        # talk:30700103:"I don't know what it is the mistress sees in a provincial Tarnished like you,"
        # talk:30700104:"but since we have the misfortune of serving the same Lady,"
        # talk:30700105:"I ask that you kindly try not to drag us all down with you."
        assert t307306000_x32(text2=30700100, flag10=1034509305, mode4=1)
    """State 4"""
    return 0

def t307306000_x3(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag5) or GetEventFlag(flag11) or GetEventFlag(flag12) or GetEventFlag(flag13) or
                GetEventFlag(flag14))
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag11) and not GetEventFlag(flag12)
            and not GetEventFlag(flag13) and not GetEventFlag(flag14))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t307306000_x4():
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

def t307306000_x5():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t307306000_x6(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t307306000_x22()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t307306000_x4()
    else:
        """State 4,7"""
        call = t307306000_x35()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t307306000_x4()
    """State 9"""
    return 0

def t307306000_x7():
    """State 0,1"""
    assert t307306000_x4()
    """State 2"""
    return 0

def t307306000_x8(flag1=3563, flag2=3561, flag3=3562, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t307306000_x25(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t307306000_x24()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t307306000_x9(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t307306000_x12(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t307306000_x16(val1=val1, z1=z1)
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
            call = t307306000_x18(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t307306000_x29() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t307306000_x14(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t307306000_x10(val2=10, val3=12):
    """State 0,1"""
    call = t307306000_x20(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t307306000_x6(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t307306000_x11(flag1=3563, val2=10, val3=12):
    """State 0,8"""
    assert t307306000_x37()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t307306000_x23()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t307306000_x4()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t307306000_x12(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t307306000_x13(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t307306000_x3(actionbutton1=actionbutton1, flag5=flag5, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t307306000_x13(machine1=_, val6=_):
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

def t307306000_x14(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t307306000_x4()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t307306000_x15()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t307306000_x30()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t307306000_x15():
    """State 0,1"""
    assert t307306000_x13(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t307306000_x16(val1=5, z1=1):
    """State 0,2"""
    assert t307306000_x26()
    """State 1"""
    call = t307306000_x17()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t307306000_x28()
    """State 4"""
    return 0

def t307306000_x17():
    """State 0,1"""
    assert t307306000_x13(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t307306000_x18(val5=12):
    """State 0,1"""
    call = t307306000_x19()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t307306000_x29()
    """State 3"""
    return 0

def t307306000_x19():
    """State 0,1"""
    assert t307306000_x13(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t307306000_x20(val2=10, val3=12):
    """State 0,5"""
    assert t307306000_x37()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t307306000_x21()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t307306000_x31()
    """Unused"""
    """State 6"""
    return 0

def t307306000_x21():
    """State 0,2"""
    call = t307306000_x13(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t307306000_x22():
    """State 0,1"""
    assert t307306000_x13(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t307306000_x23():
    """State 0,1"""
    assert t307306000_x13(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t307306000_x24():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t307306000_x25(flag1=3563, flag2=3561, flag3=3562, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t307306000_x9(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t307306000_x11(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t307306000_x10(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t307306000_x36() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t307306000_x26():
    """State 0,1"""
    assert t307306000_x27()
    """State 2"""
    return 0

def t307306000_x27():
    """State 0,1"""
    assert t307306000_x13(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t307306000_x28():
    """State 0,1"""
    call = t307306000_x13(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t307306000_x7()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t307306000_x29():
    """State 0,1"""
    call = t307306000_x13(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t307306000_x7()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t307306000_x30():
    """State 0,1"""
    call = t307306000_x13(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t307306000_x7()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t307306000_x31():
    """State 0,1"""
    call = t307306000_x13(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t307306000_x7()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t307306000_x32(text2=_, flag10=_, mode4=1):
    """State 0,5"""
    assert t307306000_x5() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag10, FlagState.On)
    """State 6"""
    return 0

def t307306000_x33(text1=30700200, flag9=1034509306, mode3=1):
    """State 0,5"""
    assert t307306000_x34() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 1"""
    # talk:30700200:"I reside...in another tower, close by."
    # talk:30700201:"Come and pay me a visit..."
    # talk:30700202:"Should you wish to be of actual service to Mistress Ranni."
    # talk:30700203:"If it were up to me, I wouldn't waste my time on the likes of you."
    # talk:30700204:"But who am I to stand against the wishes of my Lady?"
    TalkToPlayer(text1, -1, -1, 1)
    """State 4"""
    if mode3 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t307306000_x34():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t307306000_x35():
    """State 0,1"""
    assert t307306000_x13(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t307306000_x36():
    """State 0,1"""
    assert t307306000_x4()
    """State 2"""
    return 0

def t307306000_x37():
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

