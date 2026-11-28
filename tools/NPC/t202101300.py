# -*- coding: utf-8 -*-
def t202101300_1():
    """State 0,1"""
    assert GetEventFlag(13002802) and not GetEventFlag(13000800)
    """State 2"""
    # actionbutton:6000:"Talk"
    t202101300_x4(flag1=13000800, flag2=6001, flag3=6001, val1=5, val2=99, val3=100, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t202101300_1001():
    """State 0,2,3"""
    assert t202101300_x33()
    """State 1"""
    EndMachine(1001)
    Quit()

def t202101300_1102():
    """State 0,2,3"""
    t202101300_x34()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t202101300_1103():
    """State 0,2,3"""
    assert t202101300_x35()
    """State 1"""
    EndMachine(1103)
    Quit()

def t202101300_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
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

def t202101300_x1():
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

def t202101300_x2(val2=99, val3=100):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t202101300_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t202101300_x1()
    else:
        """State 4,7"""
        call = t202101300_x30()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t202101300_x1()
    """State 9"""
    return 0

def t202101300_x3():
    """State 0,1"""
    assert t202101300_x1()
    """State 2"""
    return 0

def t202101300_x4(flag1=13000800, flag2=6001, flag3=6001, val1=5, val2=99, val3=100, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t202101300_x21(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t202101300_x20()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t202101300_x5(val1=5, val2=99, val3=100, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t202101300_x8(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t202101300_x12(val1=val1, z1=z1)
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
            call = t202101300_x14(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t202101300_x25() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t202101300_x10(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t202101300_x6(val2=99, val3=100):
    """State 0,1"""
    call = t202101300_x16(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t202101300_x2(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t202101300_x7(flag1=13000800, val2=99, val3=100):
    """State 0,8"""
    assert t202101300_x32()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t202101300_x19()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t202101300_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t202101300_x8(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t202101300_x9(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t202101300_x0(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t202101300_x9(machine1=_, val6=_):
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

def t202101300_x10(val2=99, val3=100):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t202101300_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t202101300_x11()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t202101300_x26()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t202101300_x11():
    """State 0,1"""
    assert t202101300_x9(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t202101300_x12(val1=5, z1=1):
    """State 0,2"""
    assert t202101300_x22()
    """State 1"""
    call = t202101300_x13()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t202101300_x24()
    """State 4"""
    return 0

def t202101300_x13():
    """State 0,1"""
    assert t202101300_x9(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t202101300_x14(val5=12):
    """State 0,1"""
    call = t202101300_x15()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t202101300_x25()
    """State 3"""
    return 0

def t202101300_x15():
    """State 0,1"""
    assert t202101300_x9(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t202101300_x16(val2=99, val3=100):
    """State 0,5"""
    assert t202101300_x32()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t202101300_x17()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t202101300_x27()
    """Unused"""
    """State 6"""
    return 0

def t202101300_x17():
    """State 0,2"""
    call = t202101300_x9(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t202101300_x18():
    """State 0,1"""
    assert t202101300_x9(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t202101300_x19():
    """State 0,1"""
    assert t202101300_x9(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t202101300_x20():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t202101300_x21(flag1=13000800, flag2=6001, flag3=6001, val1=5, val2=99, val3=100, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t202101300_x5(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t202101300_x7(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t202101300_x6(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t202101300_x31() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t202101300_x22():
    """State 0,1"""
    assert t202101300_x23()
    """State 2"""
    return 0

def t202101300_x23():
    """State 0,1"""
    assert t202101300_x9(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t202101300_x24():
    """State 0,1"""
    call = t202101300_x9(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t202101300_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t202101300_x25():
    """State 0,1"""
    call = t202101300_x9(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t202101300_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t202101300_x26():
    """State 0,1"""
    call = t202101300_x9(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t202101300_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t202101300_x27():
    """State 0,1"""
    call = t202101300_x9(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t202101300_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t202101300_x28(text1=_, mode3=1):
    """State 0,4"""
    assert t202101300_x29() and CheckSpecificPersonTalkHasEnded(0)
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

def t202101300_x29():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t202101300_x30():
    """State 0,1"""
    assert t202101300_x9(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t202101300_x31():
    """State 0,1"""
    assert t202101300_x1()
    """State 2"""
    return 0

def t202101300_x32():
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

def t202101300_x33():
    """State 0,1"""
    call = t202101300_x38()
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    if call.Done() and CheckSpecificPersonTalkHasEnded(0):
        pass
    elif GetDistanceToPlayer() > 100:
        """State 2"""
        assert t202101300_x1()
    """State 3"""
    return 0

def t202101300_x34():
    """State 0,2"""
    call = t202101300_x36()
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    if call.Done() and CheckSpecificPersonTalkHasEnded(0):
        pass
    elif GetDistanceToPlayer() > 100:
        """State 3"""
        assert t202101300_x1()
    """State 1"""
    Quit()
    """Unused"""
    """State 4"""
    return 0

def t202101300_x35():
    """State 0,1"""
    call = t202101300_x39()
    def WhilePaused():
        GiveSpEffectToSelf(9625)
        GiveSpEffectToPlayer(9646)
    if call.Done() and CheckSpecificPersonTalkHasEnded(0):
        pass
    elif GetDistanceToPlayer() > 100:
        """State 2"""
        assert t202101300_x1()
    """State 3"""
    return 0

def t202101300_x36():
    """State 0,1"""
    assert not GetEventFlag(13009205)
    """State 8"""
    def WhilePaused():
        SetWorkValueIf(DoesSelfHaveSpEffect(9600) and not GetWorkValue(0) == 1, 0, 1)
    assert t202101300_x37()
    """State 5,4"""
    SetEventFlag(13009205, FlagState.On)
    if GetEventFlagValue(1051439235, 5) > 9:
        """State 3,7"""
        # talk:20206110:"Tis no matter. I hereby vow,"
        # talk:20206111:"that Destined Death shall not be stolen again."
        assert t202101300_x28(text1=20206110, mode3=1)
    else:
        """State 2,6"""
        # talk:20206000:"Thou, who approacheth Destined Death."
        # talk:20206001:"I will not have it stolen from me again."
        assert t202101300_x28(text1=20206000, mode3=1)
    """State 9"""
    return 0

def t202101300_x37():
    """State 0,1"""
    if GetEventFlagValue(1051439235, 5) > 9:
        """State 3,6"""
        # talk:20206100:"Tarnished. Why wouldst thou..."
        # talk:20206101:"Why..."
        assert t202101300_x28(text1=20206100, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
    else:
        """State 2"""
        """State 4"""
        pass
    """State 5"""
    assert GetWorkValue(0) == 1
    """State 7"""
    return 0

def t202101300_x38():
    """State 0,1"""
    if not GetEventFlag(13002802):
        """State 6"""
        if GetEventFlagValue(1051439235, 5) > 9:
            """State 3,9"""
            # talk:20280100:"Stay away from Destined Death."
            assert t202101300_x28(text1=20280100, mode3=1)
        else:
            """State 2,8"""
            # talk:20280000:"I shall not part with it again."
            assert t202101300_x28(text1=20280000, mode3=1)
    else:
        """State 7"""
        if GetEventFlagValue(1051439235, 5) > 9:
            """State 5,11"""
            # talk:20280300:"Cower. Before Maliketh, Marika's Black Blade."
            assert t202101300_x28(text1=20280300, mode3=1)
        else:
            """State 4,10"""
            # talk:20280200:"Cower. Before Maliketh, the Black Blade."
            assert t202101300_x28(text1=20280200, mode3=1)
    """State 12"""
    return 0

def t202101300_x39():
    """State 0,1"""
    if GetEventFlagValue(1051439235, 5) > 9:
        """State 4"""
        # talk:20280500:"Forgive me, Marika..."
        # talk:20280501:"The Golden Order...cannot be restored."
        assert t202101300_x28(text1=20280500, mode3=1)
    elif True:
        """State 2"""
        # talk:20280400:"Witless Tarnished... Why covet Destined Death?"
        # talk:20280401:"To kill what?"
        assert t202101300_x28(text1=20280400, mode3=1)
    else:
        """State 3"""
        # talk:20280490:"Witless Tarnished... Why covet Destined Death?"
        # talk:20280491:"To destroy what?"
        assert t202101300_x28(text1=20280490, mode3=1)
    """State 5"""
    return 0

