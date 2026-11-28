# -*- coding: utf-8 -*-
def t800026000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t800026000_x5(flag28=4743, flag29=4741, flag30=4742, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag31=6000, flag32=6001, flag33=6000, flag34=6000, flag35=6000, z8=1, z9=1000000, z10=1000000,
                  z11=1000000, mode3=1, mode4=1)
    Quit()

def t800026000_1000():
    """State 0,2,3"""
    assert t800026000_x42(flag5=4740, flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549)
    """State 1"""
    EndMachine(1000)
    Quit()

def t800026000_1001():
    """State 0,2,3"""
    assert t800026000_x43(flag17=1041362700, z5=1041369200)
    """State 1"""
    EndMachine(1001)
    Quit()

def t800026000_1100():
    """State 0,2,3"""
    assert t800026000_x44(flag8=1041362700, flag9=1041369200)
    """State 1"""
    EndMachine(1100)
    Quit()

def t800026000_1101():
    """State 0,2,3"""
    assert t800026000_x45(flag11=1041362700, z4=1041369200)
    """State 1"""
    EndMachine(1101)
    Quit()

def t800026000_1102():
    """State 0,2,3"""
    t800026000_x46(flag2=4740, flag3=1041362700, flag4=1041369200)
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t800026000_1103():
    """State 0,2,3"""
    assert t800026000_x47()
    """State 1"""
    EndMachine(1103)
    Quit()

def t800026000_2000():
    """State 0,2,3"""
    assert t800026000_x48(z1=4740, flag1=1041362700, z2=1041369200)
    """State 1"""
    EndMachine(2000)
    Quit()

def t800026000_80001():
    """State 0,2"""
    assert t800026000_x39(z7=1041369225, flag21=1041369222, flag22=1041369223, flag23=1041369224)
    """State 1"""
    EndMachine(80001)
    Quit()

def t800026000_80002():
    """State 0,2"""
    assert t800026000_x37()
    """State 1"""
    EndMachine(80002)
    Quit()

def t800026000_80101():
    """State 0,2"""
    assert t800026000_x41(z6=1041369225, flag18=1041369222, flag19=1041369223, flag20=1041369224)
    """State 1"""
    EndMachine(80101)
    Quit()

def t800026000_80200():
    """State 0,2"""
    assert t800026000_x36(flag13=1041362700, flag14=1041369200, flag15=1041369225)
    """State 1"""
    EndMachine(80200)
    Quit()

def t800026000_80201():
    """State 0,2"""
    assert t800026000_x38(flag24=1041369225, flag25=1041369222, flag26=1041369223, flag27=1041369224)
    """State 1"""
    EndMachine(80201)
    Quit()

def t800026000_x0(actionbutton1=6000, flag32=6001, flag37=6000, flag38=6000, flag39=6000, flag40=6000, flag31=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag32) or GetEventFlag(flag37) or GetEventFlag(flag38) or GetEventFlag(flag39) or
                GetEventFlag(flag40))
        """State 4"""
        assert not GetEventFlag(flag31)
        """State 2"""
        if (GetEventFlag(flag31) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag32) and not GetEventFlag(flag37) and not GetEventFlag(flag38)
            and not GetEventFlag(flag39) and not GetEventFlag(flag40))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t800026000_x1():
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

def t800026000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t800026000_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t800026000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t800026000_x1()
    else:
        """State 4,7"""
        call = t800026000_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t800026000_x1()
    """State 9"""
    return 0

def t800026000_x4():
    """State 0,1"""
    assert t800026000_x1()
    """State 2"""
    return 0

def t800026000_x5(flag28=4743, flag29=4741, flag30=4742, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag31=6000, flag32=6001, flag33=6000, flag34=6000, flag35=6000, z8=1, z9=1000000, z10=1000000,
                  z11=1000000, mode3=1, mode4=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t800026000_x22(flag28=flag28, flag29=flag29, flag30=flag30, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag31=flag31, flag32=flag32, flag33=flag33,
                              flag34=flag34, flag35=flag35, z8=z8, z9=z9, z10=z10, z11=z11, mode3=mode3, mode4=mode4)
        assert IsClientPlayer()
        """State 1"""
        call = t800026000_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t800026000_x6(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag31=6000, flag32=6001, flag33=6000,
                  flag34=6000, flag35=6000, z8=1, z9=1000000, z10=1000000, z11=1000000, mode3=1, mode4=1):
    """State 0"""
    while True:
        """State 2"""
        call = t800026000_x9(actionbutton1=actionbutton1, flag31=flag31, flag32=flag32, z9=z9, z10=z10, z11=z11)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t800026000_x13(val1=val1, z8=z8)
            def WhilePaused():
                ChangeCameraIf(GetDistanceToPlayer() > 2.5, -1)
                RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
                GiveSpEffectToPlayer(9640)
                SetLookAtEntityForTalkIf(mode3 == 1, -1, 0)
                SetLookAtEntityForTalkIf(mode4 == 1, 0, -1)
            def ExitPause():
                ChangeCamera(-1)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif IsAttackedBySomeone() and not DoesSelfHaveSpEffect(9626) and not DoesSelfHaveSpEffect(9627):
            pass
        elif GetEventFlag(flag35):
            Goto('L0')
        elif GetEventFlag(flag33) and not GetEventFlag(flag34) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t800026000_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t800026000_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t800026000_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t800026000_x7(val2=10, val3=12):
    """State 0,1"""
    call = t800026000_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t800026000_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t800026000_x8(flag28=4743, val2=10, val3=12):
    """State 0,8"""
    assert t800026000_x35()
    """State 1"""
    if GetEventFlag(flag28):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t800026000_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t800026000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t800026000_x9(actionbutton1=6000, flag31=6000, flag32=6001, z9=1000000, z10=1000000, z11=1000000):
    """State 0,1"""
    call = t800026000_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t800026000_x0(actionbutton1=actionbutton1, flag32=flag32, flag37=6000, flag38=6000, flag39=6000,
                flag40=6000, flag31=flag31))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800026000_x10(machine1=_, val6=_):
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

def t800026000_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t800026000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t800026000_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t800026000_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t800026000_x12():
    """State 0,1"""
    assert t800026000_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t800026000_x13(val1=5, z8=1):
    """State 0,2"""
    assert t800026000_x23()
    """State 1"""
    call = t800026000_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t800026000_x25()
    """State 4"""
    return 0

def t800026000_x14():
    """State 0,1"""
    assert t800026000_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t800026000_x15(val5=12):
    """State 0,1"""
    call = t800026000_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t800026000_x26()
    """State 3"""
    return 0

def t800026000_x16():
    """State 0,1"""
    assert t800026000_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t800026000_x17(val2=10, val3=12):
    """State 0,5"""
    assert t800026000_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t800026000_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t800026000_x28()
    """Unused"""
    """State 6"""
    return 0

def t800026000_x18():
    """State 0,2"""
    call = t800026000_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t800026000_x19():
    """State 0,1"""
    assert t800026000_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t800026000_x20():
    """State 0,1"""
    assert t800026000_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t800026000_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t800026000_x22(flag28=4743, flag29=4741, flag30=4742, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag31=6000, flag32=6001, flag33=6000, flag34=6000, flag35=6000, z8=1, z9=1000000, z10=1000000,
                   z11=1000000, mode3=1, mode4=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t800026000_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag31=flag31, flag32=flag32, flag33=flag33, flag34=flag34, flag35=flag35, z8=z8,
                             z9=z9, z10=z10, z11=z11, mode3=mode3, mode4=mode4)
        if CheckSelfDeath() or GetEventFlag(flag28):
            """State 3"""
            Label('L0')
            call = t800026000_x8(flag28=flag28, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag28):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag29) or GetEventFlag(flag30):
            """State 2"""
            call = t800026000_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag28):
                Goto('L0')
            elif not GetEventFlag(flag29) and not GetEventFlag(flag30):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t800026000_x34() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t800026000_x23():
    """State 0,1"""
    assert t800026000_x24()
    """State 2"""
    return 0

def t800026000_x24():
    """State 0,1"""
    assert t800026000_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t800026000_x25():
    """State 0,1"""
    call = t800026000_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t800026000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800026000_x26():
    """State 0,1"""
    call = t800026000_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t800026000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800026000_x27():
    """State 0,1"""
    call = t800026000_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t800026000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800026000_x28():
    """State 0,1"""
    call = t800026000_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t800026000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800026000_x29(text5=_, flag36=_, mode7=1):
    """State 0,5"""
    assert t800026000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text5, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode7 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag36, FlagState.On)
    """State 6"""
    return 0

def t800026000_x30(text1=_, mode6=1):
    """State 0,4"""
    assert t800026000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode6 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t800026000_x31(text4=_, mode5=1):
    """State 0,4"""
    assert t800026000_x32() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text4, -1, -1, 1)
    """State 3"""
    if mode5 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t800026000_x32():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t800026000_x33():
    """State 0,1"""
    assert t800026000_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t800026000_x34():
    """State 0,1"""
    assert t800026000_x1()
    """State 2"""
    return 0

def t800026000_x35():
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

def t800026000_x36(flag13=1041362700, flag14=1041369200, flag15=1041369225):
    """State 0"""
    if not GetEventFlag(0 + flag13):
        """State 1"""
        if (not GetEventFlag(1041369224) and not GetEventFlag(1044349225) and not GetEventFlag(1045369225) and
            not GetEventFlag(1043399225)):
            """State 4,8"""
            assert t800026000_x55(text3=95004000, flag16=3, flag7=flag14, mode2=1)
        else:
            """State 5,10"""
            assert t800026000_x55(text3=95200000, flag16=3, flag7=flag14, mode2=1)
            """State 6"""
            SetEventFlag(flag15, FlagState.On)
            """State 7"""
            SetEventFlag(1041369222, FlagState.Off)
            SetEventFlag(1041369223, FlagState.Off)
            SetEventFlag(1041369224, FlagState.Off)
            SetEventFlag(1044349223, FlagState.Off)
            SetEventFlag(1044349224, FlagState.Off)
            SetEventFlag(1044349225, FlagState.Off)
            SetEventFlag(1045369223, FlagState.Off)
            SetEventFlag(1045369224, FlagState.Off)
            SetEventFlag(1045369225, FlagState.Off)
            SetEventFlag(1043399223, FlagState.Off)
            SetEventFlag(1043399224, FlagState.Off)
            SetEventFlag(1043399225, FlagState.Off)
        """State 2"""
        SetEventFlag(0 + flag13, FlagState.On)
    else:
        """State 3,9"""
        assert t800026000_x30(text1=95004200, mode6=1)
    """State 11"""
    return 0

def t800026000_x37():
    """State 0"""
    if GetEventFlag(1041369220) and GetEventFlag(1041369221):
        """State 2,3"""
        SetEventFlag(1041369220, FlagState.Off)
        SetEventFlag(1041369221, FlagState.Off)
    else:
        """State 1"""
        pass
    """State 4"""
    if not GetEventFlag(1041369220):
        """State 5,7"""
        assert t800026000_x29(text5=95206000, flag36=1041369220, mode7=1)
    elif not GetEventFlag(1041369221):
        """State 6,8"""
        assert t800026000_x29(text5=95206100, flag36=1041369221, mode7=1)
    """State 9"""
    return 0

def t800026000_x38(flag24=1041369225, flag25=1041369222, flag26=1041369223, flag27=1041369224):
    """State 0"""
    if not GetEventFlag(flag24):
        """State 2,8"""
        call = t800026000_x40(flag18=flag25, flag19=flag26, flag20=flag27)
        if call.Done() and GetWorkValue(0) == GetEventFlagValue(1300, 8):
            """State 3,5"""
            assert t800026000_x30(text1=95004400, mode6=1)
        elif call.Done():
            """State 4,6"""
            assert t800026000_x30(text1=95008200, mode6=1)
    else:
        """State 1,7"""
        assert t800026000_x30(text1=95200100, mode6=1)
    """State 9"""
    return 0

def t800026000_x39(z7=1041369225, flag21=1041369222, flag22=1041369223, flag23=1041369224):
    """State 0,7"""
    call = t800026000_x40(flag18=flag21, flag19=flag22, flag20=flag23)
    if call.Done() and not GetWorkValue(0) == GetEventFlagValue(1300, 8):
        """State 1,4"""
        assert t800026000_x30(text1=95008200, mode6=1)
    elif call.Done() and DidYouDoSomethingInTheMenu(0):
        """State 2,5"""
        assert t800026000_x30(text1=95002500, mode6=1)
    elif call.Done():
        """State 3,6"""
        assert t800026000_x30(text1=95002400, mode6=1)
    """State 8"""
    return 0

def t800026000_x40(flag18=1041369222, flag19=1041369223, flag20=1041369224):
    """State 0"""
    if not DidYouDoSomethingInTheMenu(0):
        """State 1"""
        pass
    elif GetEventFlag(1041362703):
        """State 2"""
        pass
    elif not GetEventFlag(flag18):
        """State 4,7"""
        SetEventFlag(flag18, FlagState.On)
        """State 10"""
        Label('L0')
        SetEventFlag(1041362703, FlagState.On)
    elif not GetEventFlag(flag19):
        """State 6,8"""
        SetEventFlag(flag19, FlagState.On)
        Goto('L0')
    elif not GetEventFlag(flag20):
        """State 5,9"""
        SetEventFlag(flag20, FlagState.On)
        Goto('L0')
    else:
        """State 3"""
        pass
    """State 11"""
    return 0

def t800026000_x41(z6=1041369225, flag18=1041369222, flag19=1041369223, flag20=1041369224):
    """State 0,7"""
    call = t800026000_x40(flag18=flag18, flag19=flag19, flag20=flag20)
    if call.Done() and not GetWorkValue(0) == GetEventFlagValue(1300, 8):
        """State 1,4"""
        assert t800026000_x30(text1=95008200, mode6=1)
    elif call.Done() and DidYouDoSomethingInTheMenu(0):
        """State 2,5"""
        assert t800026000_x30(text1=95000500, mode6=1)
    elif call.Done():
        """State 3,6"""
        assert t800026000_x30(text1=95002400, mode6=1)
    """State 8"""
    return 0

def t800026000_x42(flag5=4740, flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0,1"""
    def WhilePaused():
        GiveSpEffectToSelf(9610)
    assert t800026000_x98(flag5=flag5, flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    """State 2"""
    return 0

def t800026000_x43(flag17=1041362700, z5=1041369200):
    """State 0"""
    if GetEventFlag(6 + flag17):
        """State 1,3"""
        assert t800026000_x31(text4=95090800, mode5=1)
    else:
        """State 2,4"""
        assert t800026000_x31(text4=95090900, mode5=1)
    """State 5"""
    return 0

def t800026000_x44(flag8=1041362700, flag9=1041369200):
    """State 0,1"""
    assert t800026000_x97(flag8=flag8, flag9=flag9)
    """State 2"""
    return 0

def t800026000_x45(flag11=1041362700, z4=1041369200):
    """State 0"""
    if not GetEventFlag(7 + flag11):
        """State 1,3"""
        assert t800026000_x56(text2=95090000, flag12=7, flag1=flag11, mode1=1)
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t800026000_x46(flag2=4740, flag3=1041362700, flag4=1041369200):
    """State 0"""
    if not DoesSelfHaveSpEffect(9602):
        """State 1"""
        t800026000_x99(flag2=flag2, flag3=flag3, flag4=flag4)
        def WhilePaused():
            GiveSpEffectToSelf(9612)
        Quit()
    else:
        """State 2"""
        t800026000_x100(flag2=flag2, flag3=flag3, flag4=flag4)
        def ExitPause():
            GiveSpEffectToSelf(9612)
        Quit()
    """Unused"""
    """State 3"""
    return 0

def t800026000_x47():
    """State 0,1,3"""
    assert t800026000_x31(text4=95091100, mode5=1)
    """State 5"""
    Label('L0')
    return 0
    """Unused"""
    """State 2,4"""
    assert t800026000_x31(text4=95091000, mode5=1)
    Goto('L0')

def t800026000_x48(z1=4740, flag1=1041362700, z2=1041369200):
    """State 0,1"""
    assert t800026000_x101(z1=z1, flag1=flag1, z2=z2)
    """State 2"""
    return 0

def t800026000_x49(flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0"""
    if GetEventFlag(4980):
        """State 1"""
        assert t800026000_x50(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4982):
        """State 2"""
        assert t800026000_x52(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4983):
        """State 3"""
        assert t800026000_x53(flag6=flag6, flag7=flag7)
    """State 5"""
    Label('L0')
    return 0
    """Unused"""
    """State 4"""
    assert t800026000_x61(flag6=flag6, flag7=flag7)
    Goto('L0')

def t800026000_x50(flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0,1"""
    assert t800026000_x54(flag6=flag6, flag7=flag7)
    """State 2"""
    assert t800026000_x57(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    """State 3"""
    assert t800026000_x95()
    """State 4"""
    return 0

def t800026000_x51(flag6=1041362700, flag7=1041369200, text1=_):
    """State 0,3"""
    assert t800026000_x30(text1=text1, mode6=1)
    """State 1"""
    SetEventFlag(48 + flag7, FlagState.On)
    """State 2"""
    SetEventFlag(6 + flag6, FlagState.On)
    """State 4"""
    assert t800026000_x56(text2=95090505, flag12=5, flag1=flag6, mode1=1)
    """State 5"""
    return 0

def t800026000_x52(flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0,1"""
    assert t800026000_x62(flag6=flag6, flag7=flag7)
    """State 2"""
    assert t800026000_x57(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    """State 3"""
    assert t800026000_x64()
    """State 4"""
    return 0

def t800026000_x53(flag6=1041362700, flag7=1041369200):
    """State 0,1"""
    assert t800026000_x65(flag6=flag6, flag7=flag7)
    """State 2"""
    return 0

def t800026000_x54(flag6=1041362700, flag7=1041369200):
    """State 0,3"""
    call = t800026000_x10(machine1=80000, val6=80000)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x59(flag6=flag6, flag7=flag7)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x55(text3=_, flag16=_, flag7=_, mode2=1):
    """State 0,5"""
    assert t800026000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode2 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag16 + flag7, FlagState.On)
    """State 6"""
    return 0

def t800026000_x56(text2=_, flag12=_, flag1=_, mode1=1):
    """State 0,5"""
    assert t800026000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag12 + flag1, FlagState.On)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 1)
    """State 4"""
    if mode1 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t800026000_x57(flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0,3"""
    ClearPreviousMenuSelection()
    ClearTalkActionState()
    SetWorkValue(0, GetEventFlagValue(1300, 8))
    while True:
        """State 1"""
        ClearTalkListData()
        """State 2"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000011:"Sell"
        AddTalkListData(2, 20000011, -1)
        # action:20000000:"Talk"
        AddTalkListData(3, 20000000, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6"""
            OpenRegularShop(shop1, shop2)
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 7"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 3:
            """State 8"""
            assert t800026000_x58(flag6=flag6, flag7=flag7) and CheckSpecificPersonTalkHasEnded(0)
        else:
            """State 9"""
            return 0

def t800026000_x58(flag6=1041362700, flag7=1041369200):
    """State 0"""
    if GetEventFlag(4980):
        """State 1,4"""
        assert t800026000_x91(flag6=flag6, flag7=flag7)
    else:
        """State 2,3"""
        assert t800026000_x30(text1=95006500, mode6=1)
    """State 5"""
    return 0

def t800026000_x59(flag6=1041362700, flag7=1041369200):
    """State 0"""
    if not GetEventFlag(0 + flag6):
        """State 2"""
        if not GetEventFlag(4985):
            """State 3,6"""
            assert t800026000_x55(text3=95000100, flag16=1, flag7=flag7, mode2=1)
        else:
            """State 4,7"""
            assert t800026000_x55(text3=95000200, flag16=1, flag7=flag7, mode2=1)
        """State 5"""
        SetEventFlag(0 + flag6, FlagState.On)
    else:
        """State 1,8"""
        assert t800026000_x30(text1=95000300, mode6=1)
    """State 9"""
    return 0

def t800026000_x60():
    """State 0"""
    if not GetWorkValue(0) == GetEventFlagValue(1300, 8):
        """State 1,4"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x30(text1=95008200, mode6=1)
    elif DidYouDoSomethingInTheMenu(0):
        """State 2,5"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x30(text1=95000500, mode6=1)
    else:
        """State 3,6"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x30(text1=95002400, mode6=1)
    """State 7"""
    return 0

def t800026000_x61(flag6=1041362700, flag7=1041369200):
    """State 0,1"""
    SetEventFlag(5 + flag6, FlagState.On)
    def ExitPause():
        SetEventFlag(6 + flag6, FlagState.On)
    assert t800026000_x51(flag6=flag6, flag7=flag7, text1=95090500)
    """State 2"""
    return 0

def t800026000_x62(flag6=1041362700, flag7=1041369200):
    """State 0,3"""
    call = t800026000_x10(machine1=81000, val6=81000)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x63(flag6=flag6, flag7=flag7)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x63(flag6=1041362700, flag7=1041369200):
    """State 0"""
    if not GetEventFlag(4 + flag7):
        """State 2,4"""
        assert t800026000_x55(text3=95010000, flag16=1, flag7=flag7, mode2=1)
        """State 3"""
        SetEventFlag(4 + flag7, FlagState.On)
    else:
        """State 1,5"""
        assert t800026000_x30(text1=95010300, mode6=1)
    """State 6"""
    return 0

def t800026000_x64():
    """State 0,1"""
    def ExitPause():
        RequestAnimation(20012, -1)
    assert t800026000_x30(text1=95010600, mode6=1)
    """State 2"""
    return 0

def t800026000_x65(flag6=1041362700, flag7=1041369200):
    """State 0,3"""
    call = t800026000_x10(machine1=82000, val6=82000)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x66(flag6=flag6, flag7=flag7)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x66(flag6=1041362700, flag7=1041369200):
    """State 0"""
    if not GetEventFlag(5 + flag7):
        """State 2,4"""
        assert t800026000_x55(text3=95010700, flag16=1, flag7=flag7, mode2=1)
        """State 3"""
        SetEventFlag(5 + flag7, FlagState.On)
    else:
        """State 1,5"""
        assert t800026000_x30(text1=95011000, mode6=1)
    """State 6"""
    return 0

def t800026000_x67(flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0"""
    if GetEventFlag(4980):
        """State 1"""
        assert t800026000_x68(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4982):
        """State 3"""
        assert t800026000_x73(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4983):
        """State 4"""
        assert t800026000_x76(flag6=flag6, flag7=flag7)
    """State 5"""
    Label('L0')
    return 0
    """Unused"""
    """State 2"""
    assert t800026000_x72(flag6=flag6, flag7=flag7)
    Goto('L0')

def t800026000_x68(flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0,2"""
    assert t800026000_x69(flag6=flag6, flag7=flag7)
    """State 1"""
    assert t800026000_x57(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    """State 3"""
    assert t800026000_x96()
    """State 4"""
    return 0

def t800026000_x69(flag6=1041362700, flag7=1041369200):
    """State 0,3"""
    call = t800026000_x10(machine1=80100, val6=80100)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x70(flag6=flag6, flag7=flag7)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x70(flag6=1041362700, flag7=1041369200):
    """State 0"""
    if not GetEventFlag(0 + flag6):
        """State 2,4"""
        assert t800026000_x55(text3=95002000, flag16=2, flag7=flag7, mode2=1)
        """State 3"""
        SetEventFlag(0 + flag6, FlagState.On)
    else:
        """State 1,5"""
        assert t800026000_x30(text1=95002200, mode6=1)
    """State 6"""
    return 0

def t800026000_x71():
    """State 0"""
    if not GetWorkValue(0) == GetEventFlagValue(1300, 8):
        """State 1,4"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x30(text1=95008200, mode6=1)
    elif DidYouDoSomethingInTheMenu(0):
        """State 2,5"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x30(text1=95002500, mode6=1)
    else:
        """State 3,6"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x30(text1=95002400, mode6=1)
    """State 7"""
    return 0

def t800026000_x72(flag6=1041362700, flag7=1041369200):
    """State 0,1"""
    SetEventFlag(5 + flag6, FlagState.On)
    def ExitPause():
        SetEventFlag(6 + flag6, FlagState.On)
    assert t800026000_x51(flag6=flag6, flag7=flag7, text1=95090500)
    """State 2"""
    return 0

def t800026000_x73(flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0,3"""
    assert t800026000_x74(flag6=flag6, flag7=flag7)
    """State 1"""
    assert t800026000_x57(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    """State 2"""
    assert t800026000_x64()
    """State 4"""
    return 0

def t800026000_x74(flag6=1041362700, flag7=1041369200):
    """State 0,3"""
    call = t800026000_x10(machine1=81100, val6=81100)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x75(flag6=flag6, flag7=flag7)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x75(flag6=1041362700, flag7=1041369200):
    """State 0"""
    if not GetEventFlag(4 + flag7):
        """State 2,4"""
        assert t800026000_x55(text3=95010100, flag16=2, flag7=flag7, mode2=1)
        """State 3"""
        SetEventFlag(4 + flag7, FlagState.On)
    else:
        """State 1,5"""
        assert t800026000_x30(text1=95010400, mode6=1)
    """State 6"""
    return 0

def t800026000_x76(flag6=1041362700, flag7=1041369200):
    """State 0,1"""
    assert t800026000_x77(flag6=flag6, flag7=flag7)
    """State 2"""
    return 0

def t800026000_x77(flag6=1041362700, flag7=1041369200):
    """State 0,3"""
    call = t800026000_x10(machine1=82100, val6=82100)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x78(flag6=flag6, flag7=flag7)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x78(flag6=1041362700, flag7=1041369200):
    """State 0"""
    if not GetEventFlag(5 + flag7):
        """State 2,4"""
        assert t800026000_x55(text3=95010800, flag16=2, flag7=flag7, mode2=1)
        """State 3"""
        SetEventFlag(5 + flag7, FlagState.On)
    else:
        """State 1,5"""
        assert t800026000_x30(text1=95011000, mode6=1)
    """State 6"""
    return 0

def t800026000_x79(flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0"""
    if GetEventFlag(4980):
        """State 1"""
        assert t800026000_x80(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4982):
        """State 3"""
        assert t800026000_x85(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4983):
        """State 4"""
        assert t800026000_x88(flag6=flag6, flag7=flag7)
    """State 5"""
    Label('L0')
    return 0
    """Unused"""
    """State 2"""
    assert t800026000_x84(flag6=flag6, flag7=flag7)
    Goto('L0')

def t800026000_x80(flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0,2"""
    assert t800026000_x81(flag6=flag6, flag7=flag7)
    """State 1"""
    assert t800026000_x57(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    """State 3"""
    assert t800026000_x94()
    """State 4"""
    return 0

def t800026000_x81(flag6=1041362700, flag7=1041369200):
    """State 0,3"""
    call = t800026000_x10(machine1=80200, val6=80200)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x82(flag6=flag6, flag7=flag7)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x82(flag6=1041362700, flag7=1041369200):
    """State 0"""
    if not GetEventFlag(0 + flag6):
        """State 2,4"""
        assert t800026000_x55(text3=95004000, flag16=3, flag7=flag7, mode2=1)
        """State 3"""
        SetEventFlag(0 + flag6, FlagState.On)
    else:
        """State 1,5"""
        assert t800026000_x30(text1=95004200, mode6=1)
    """State 6"""
    return 0

def t800026000_x83():
    """State 0"""
    if not GetWorkValue(0) == GetEventFlagValue(1300, 8):
        """State 1,3"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x30(text1=95008200, mode6=1)
    else:
        """State 2,4"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x30(text1=95004400, mode6=1)
    """State 5"""
    return 0

def t800026000_x84(flag6=1041362700, flag7=1041369200):
    """State 0,1"""
    SetEventFlag(5 + flag6, FlagState.On)
    def ExitPause():
        SetEventFlag(6 + flag6, FlagState.On)
    assert t800026000_x51(flag6=flag6, flag7=flag7, text1=95090590)
    """State 2"""
    return 0

def t800026000_x85(flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0,3"""
    assert t800026000_x86(z3=0, flag10=0)
    """State 1"""
    assert t800026000_x57(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    """State 2"""
    assert t800026000_x64()
    """State 4"""
    return 0

def t800026000_x86(z3=0, flag10=0):
    """State 0,3"""
    call = t800026000_x10(machine1=81200, val6=81200)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x87(z3=z3, flag10=flag10)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x87(z3=0, flag10=0):
    """State 0"""
    if not GetEventFlag(4 + flag10):
        """State 2,4"""
        assert t800026000_x55(text3=95010200, flag16=3, flag7=flag10, mode2=1)
        """State 3"""
        SetEventFlag(4 + flag10, FlagState.On)
    else:
        """State 1,5"""
        assert t800026000_x30(text1=95010500, mode6=1)
    """State 6"""
    return 0

def t800026000_x88(flag6=1041362700, flag7=1041369200):
    """State 0,1"""
    assert t800026000_x89(flag6=flag6, flag7=flag7)
    """State 2"""
    return 0

def t800026000_x89(flag6=1041362700, flag7=1041369200):
    """State 0,3"""
    call = t800026000_x10(machine1=82200, val6=82200)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x90(flag6=flag6, flag7=flag7)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x90(flag6=1041362700, flag7=1041369200):
    """State 0"""
    if not GetEventFlag(5 + flag7):
        """State 2,4"""
        assert t800026000_x55(text3=95010900, flag16=3, flag7=flag7, mode2=1)
        """State 3"""
        SetEventFlag(5 + flag7, FlagState.On)
    else:
        """State 1,5"""
        assert t800026000_x30(text1=95011000, mode6=1)
    """State 6"""
    return 0

def t800026000_x91(flag6=1041362700, flag7=1041369200):
    """State 0,1"""
    assert t800026000_x10(machine1=80002, val6=80002)
    """State 2"""
    return 0

def t800026000_x92(flag3=1041362700, flag4=1041369200):
    """State 0"""
    if not GetEventFlag(5 + flag3):
        """State 2"""
        if not GetEventFlag(48 + flag4):
            """State 4,6"""
            SetEventFlag(5 + flag3, FlagState.On)
            """State 8"""
            assert t800026000_x56(text2=95090100, flag12=48, flag1=flag4, mode1=1)
        else:
            """State 5,7"""
            SetEventFlag(5 + flag3, FlagState.On)
            """State 9"""
            assert t800026000_x31(text4=95090300, mode5=1)
    else:
        """State 3"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 10"""
    return 0

def t800026000_x93(flag3=1041362700, flag4=1041369200):
    """State 0"""
    if not GetEventFlag(5 + flag3):
        """State 2"""
        if not GetEventFlag(48 + flag4):
            """State 4,8"""
            assert t800026000_x56(text2=95090190, flag12=48, flag1=flag4, mode1=1)
        else:
            """State 5,7"""
            SetEventFlag(5 + flag3, FlagState.On)
            """State 9"""
            assert t800026000_x31(text4=95090390, mode5=1)
    else:
        """State 3"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 6"""
    SetEventFlag(5 + flag3, FlagState.On)
    Quit()
    """State 10"""
    return 0

def t800026000_x94():
    """State 0,3"""
    call = t800026000_x10(machine1=80201, val6=80201)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x83()
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x95():
    """State 0,3"""
    call = t800026000_x10(machine1=80001, val6=80001)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x60()
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x96():
    """State 0,3"""
    call = t800026000_x10(machine1=80101, val6=80101)
    if call.Get() == 1:
        """State 2,4"""
        assert t800026000_x71()
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800026000_x97(flag8=1041362700, flag9=1041369200):
    """State 0,1,2"""
    SetEventFlag(8 + flag9, FlagState.On)
    """State 3"""
    assert t800026000_x56(text2=95090000, flag12=8, flag1=flag8, mode1=1)
    """State 4"""
    return 0

def t800026000_x98(flag5=4740, flag6=1041362700, flag7=1041369200, shop1=100525, shop2=100549):
    """State 0"""
    if GetEventFlag(5 + flag5):
        """State 1"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x49(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    elif GetEventFlag(6 + flag5):
        """State 2"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x67(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    elif GetEventFlag(7 + flag5):
        """State 3"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800026000_x79(flag6=flag6, flag7=flag7, shop1=shop1, shop2=shop2)
    """State 4"""
    return 0

def t800026000_x99(flag2=4740, flag3=1041362700, flag4=1041369200):
    """State 0"""
    if GetEventFlag(5 + flag2) or GetEventFlag(6 + flag2):
        """State 1"""
        t800026000_x92(flag3=flag3, flag4=flag4)
        Quit()
    elif GetEventFlag(7 + flag2):
        """State 2"""
        t800026000_x93(flag3=flag3, flag4=flag4)
        Quit()
    """Unused"""
    """State 3"""
    return 0

def t800026000_x100(flag2=4740, flag3=1041362700, flag4=1041369200):
    """State 0,6"""
    # actionbutton:6000:"Talk"
    call = t800026000_x0(actionbutton1=6000, flag32=6001, flag37=6000, flag38=6000, flag39=6000, flag40=6000, flag31=6000)
    if call.Done():
        """State 1"""
        pass
    elif IsPlayerAttacking():
        """State 5"""
        pass
    elif GetEventFlag(8 + flag3):
        """State 2"""
        pass
    """State 3,4"""
    if GetEventFlag(5 + flag2) or GetEventFlag(6 + flag2):
        """State 7"""
        t800026000_x92(flag3=flag3, flag4=flag4)
        def WhilePaused():
            GiveSpEffectToSelf(9612)
        Quit()
    elif GetEventFlag(7 + flag2):
        """State 8"""
        t800026000_x93(flag3=flag3, flag4=flag4)
        def WhilePaused():
            GiveSpEffectToSelf(9612)
        Quit()
    """Unused"""
    """State 9"""
    return 0

def t800026000_x101(z1=4740, flag1=1041362700, z2=1041369200):
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6000:"Talk"
        call = t800026000_x0(actionbutton1=6000, flag32=6001, flag37=6000, flag38=6000, flag39=6000, flag40=6000,
                             flag31=6000)
        if call.Done():
            break
        elif GetEventFlag(8 + flag1) and not GetEventFlag(9 + flag1):
            """State 1,3"""
            assert t800026000_x56(text2=95090000, flag12=9, flag1=flag1, mode1=1)
    """State 4"""
    return 0

