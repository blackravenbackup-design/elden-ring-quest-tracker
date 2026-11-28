# -*- coding: utf-8 -*-
def t334001000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t334001000_x6(flag1=4223, flag2=4221, flag3=4222, val1=5, val2=10, val3=12, val4=30, val5=30, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    def WhilePaused():
        GiveSpEffectToSelfIf(not GetEventFlag(10009705), 9620)
    Quit()

def t334001000_1000():
    """State 0,2,3"""
    assert t334001000_x37()
    """State 1"""
    EndMachine(1000)
    Quit()

def t334001000_1001():
    """State 0,2,3"""
    assert t334001000_x38()
    """State 1"""
    EndMachine(1001)
    Quit()

def t334001000_1101():
    """State 0,2,3"""
    assert t334001000_x39()
    """State 1"""
    EndMachine(1101)
    Quit()

def t334001000_1102():
    """State 0,2,3"""
    t334001000_x40()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t334001000_1103():
    """State 0,2,3"""
    assert t334001000_x41()
    """State 1"""
    EndMachine(1103)
    Quit()

def t334001000_2000():
    """State 0,2,3"""
    assert t334001000_x42()
    """State 1"""
    EndMachine(2000)
    Quit()

def t334001000_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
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

def t334001000_x1():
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

def t334001000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t334001000_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t334001000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t334001000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t334001000_x1()
    else:
        """State 4,7"""
        call = t334001000_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t334001000_x1()
    """State 9"""
    return 0

def t334001000_x5():
    """State 0,1"""
    assert t334001000_x1()
    """State 2"""
    return 0

def t334001000_x6(flag1=4223, flag2=4221, flag3=4222, val1=5, val2=10, val3=12, val4=30, val5=30, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t334001000_x23(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t334001000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t334001000_x7(val1=5, val2=10, val3=12, val4=30, val5=30, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t334001000_x10(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t334001000_x14(val1=val1, z1=z1)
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
            call = t334001000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t334001000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t334001000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t334001000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t334001000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t334001000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t334001000_x9(flag1=4223, val2=10, val3=12):
    """State 0,8"""
    assert t334001000_x36()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t334001000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t334001000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t334001000_x10(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t334001000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t334001000_x0(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t334001000_x11(machine1=_, val6=_):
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

def t334001000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t334001000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t334001000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t334001000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t334001000_x13():
    """State 0,1"""
    assert t334001000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t334001000_x14(val1=5, z1=1):
    """State 0,2"""
    assert t334001000_x24()
    """State 1"""
    call = t334001000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t334001000_x26()
    """State 4"""
    return 0

def t334001000_x15():
    """State 0,1"""
    assert t334001000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t334001000_x16(val5=30):
    """State 0,1"""
    call = t334001000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t334001000_x27()
    """State 3"""
    return 0

def t334001000_x17():
    """State 0,1"""
    assert t334001000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t334001000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t334001000_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t334001000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t334001000_x29()
    """Unused"""
    """State 6"""
    return 0

def t334001000_x19():
    """State 0,2"""
    call = t334001000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t334001000_x20():
    """State 0,1"""
    assert t334001000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t334001000_x21():
    """State 0,1"""
    assert t334001000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t334001000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t334001000_x23(flag1=4223, flag2=4221, flag3=4222, val1=5, val2=10, val3=12, val4=30, val5=30, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t334001000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t334001000_x9(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t334001000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t334001000_x35() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t334001000_x24():
    """State 0,1"""
    assert t334001000_x25()
    """State 2"""
    return 0

def t334001000_x25():
    """State 0,1"""
    assert t334001000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t334001000_x26():
    """State 0,1"""
    call = t334001000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t334001000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t334001000_x27():
    """State 0,1"""
    call = t334001000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t334001000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t334001000_x28():
    """State 0,1"""
    call = t334001000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t334001000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t334001000_x29():
    """State 0,1"""
    call = t334001000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t334001000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t334001000_x30(text3=_, mode5=1):
    """State 0,4"""
    assert t334001000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t334001000_x31(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t334001000_x33() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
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

def t334001000_x32(text1=_, mode3=1):
    """State 0,4"""
    assert t334001000_x33() and CheckSpecificPersonTalkHasEnded(0)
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

def t334001000_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t334001000_x34():
    """State 0,1"""
    assert t334001000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t334001000_x35():
    """State 0,1"""
    assert t334001000_x1()
    """State 2"""
    return 0

def t334001000_x36():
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

def t334001000_x37():
    """State 0,1"""
    if GetEventFlag(4225):
        """State 2"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t334001000_x43()
    elif GetEventFlag(4226):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t334001000_x44()
    elif GetEventFlag(4227):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t334001000_x45()
    elif GetEventFlag(4228):
        """State 5"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t334001000_x46()
    elif GetEventFlag(4229):
        """State 6"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t334001000_x47()
    """State 7"""
    return 0

def t334001000_x38():
    """State 0,1"""
    # talk:33480300:"You wouldn't even register as a threat to father."
    # talk:33480301:"Hurry up and die."
    assert t334001000_x32(text1=33480300, mode3=1)
    """State 2"""
    return 0

def t334001000_x39():
    """State 0,1"""
    if not GetEventFlag(10002780):
        """State 5"""
        # talk:33480000:" "
        assert t334001000_x32(text1=33480000, mode3=1)
        """State 3"""
        SetEventFlag(10002780, FlagState.On)
    elif not GetEventFlag(10002781):
        """State 6"""
        # talk:33480100:"What do you intend?"
        # talk:33480101:"Such conduct ill befits a warrior."
        assert t334001000_x32(text1=33480100, mode3=1)
        """State 4"""
        SetEventFlag(10002781, FlagState.On)
    else:
        """State 2"""
        pass
    """State 7"""
    return 0

def t334001000_x40():
    """State 0,2"""
    if not GetEventFlag(10009703):
        """State 3"""
        # talk:33480200:"I see. You are but a simple villain."
        # talk:33480201:"Let the scars remind you; this lesson comes from Nepheli Loux!"
        assert t334001000_x31(text2=33480200, flag9=10009703, mode4=1)
    else:
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 4"""
    return 0

def t334001000_x41():
    """State 0,1"""
    # talk:33480400:"Father... I am slain."
    # talk:33480401:"Please...become Elden Lord..."
    assert t334001000_x32(text1=33480400, mode3=1)
    """State 2"""
    return 0

def t334001000_x42():
    """State 0"""
    while True:
        """State 1"""
        if not GetEventFlag(4225):
            break
        else:
            """State 4"""
            call = t334001000_x48()
            if call.Done():
                pass
            elif not GetEventFlag(4225):
                continue
        """State 5"""
        Label('L0')
        return 0
    """State 3"""
    # actionbutton:6000:"Talk"
    call = t334001000_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000)
    if call.Done():
        Goto('L0')
    elif GetEventFlag(11109919):
        """State 2"""
        Quit()

def t334001000_x43():
    """State 0,1"""
    assert t334001000_x49()
    """State 2"""
    return 0

def t334001000_x44():
    """State 0,1"""
    assert t334001000_x50()
    """State 2"""
    return 0

def t334001000_x45():
    """State 0,1"""
    assert t334001000_x51()
    """State 2"""
    return 0

def t334001000_x46():
    """State 0,2"""
    SetEventFlag(10009714, FlagState.On)
    """State 1"""
    if not GetEventFlag(11109916):
        """State 3"""
        assert t334001000_x52()
    elif not GetEventFlag(11109921):
        """State 4"""
        assert t334001000_x53()
    else:
        """State 5"""
        assert t334001000_x54()
    """State 6"""
    return 0

def t334001000_x47():
    """State 0,1"""
    assert t334001000_x55()
    """State 2"""
    return 0

def t334001000_x48():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6000:"Talk"
        call = t334001000_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                             flag4=6000)
        if call.Done():
            break
        elif GetEventFlag(10002784) and not GetEventFlag(10002785) and not GetEventFlag(10009705):
            pass
        """State 3"""
        # talk:33400100:"Be proud. You were a fine warrior."
        # talk:33400101:"Your only mistake was your choice of master."
        # talk:33400102:"Let the winds lift you, to a higher place."
        call = t334001000_x31(text2=33400100, flag9=10002785, mode4=1)
        if call.Done():
            pass
        elif GetEventFlag(10009705):
            """State 1"""
            pass
    """State 4"""
    return 0

def t334001000_x49():
    """State 0,1"""
    if not GetEventFlag(10009705):
        """State 5"""
        # talk:33400200:"Well, who do we have here?"
        # talk:33400201:"Tarnished, are you? Clearly not one of Godrick's lot."
        # talk:33400202:"I am Nepheli Loux. Tarnished and warrior, like you."
        # talk:33400203:"I'm here by decree of my father."
        # talk:33400204:"How utterly repellant this is."
        # talk:33400205:"This "grafting" of Godrick's ill befits a Lord."
        # talk:33400206:"He's tainted the very winds."
        assert t334001000_x30(text3=33400200, mode5=1)
        """State 3"""
        SetEventFlag(10009705, FlagState.On)
    elif not GetEventFlag(10009706):
        """State 6"""
        # talk:33400300:"If you intend to challenge Godrick,"
        # talk:33400301:"I ask you call upon me."
        # talk:33400302:"The winds run foul with his deeds."
        # talk:33400303:"I'm certain father would permit me aid the fight."
        assert t334001000_x30(text3=33400300, mode5=1)
        """State 2"""
        SetEventFlag(10009706, FlagState.On)
        """State 4"""
        SetEventFlag(10009709, FlagState.On)
    else:
        """State 7"""
        # talk:33400400:"Apologies, but I've idled long enough."
        # talk:33400401:"As fellow Tarnished we must each follow our own guidance."
        # talk:33400402:"Down whatever road takes us to the throne of Elden Lord."
        assert t334001000_x30(text3=33400400, mode5=1)
    """State 8"""
    return 0

def t334001000_x50():
    """State 0,1"""
    if GetEventFlag(11109905):
        """State 2"""
        if not GetEventFlag(11109906):
            """State 13"""
            if not GetEventFlag(11109656):
                """State 18"""
                # talk:33401100:"Ah, yes."
                # talk:33401101:"I wonder if you've met my foster father?"
                # talk:33401102:"He's in his study. The room Ensha's guarding just over there."
                # talk:33401103:"If you haven't already, I advise you introduce yourself."
                # talk:33401104:"Father is leader of the Roundtable."
                # talk:33401105:"I'm sure talking to him will be worth your while."
                assert t334001000_x30(text3=33401100, mode5=1)
            else:
                """State 22"""
                # talk:33401110:"Ah, yes."
                # talk:33401111:"I wonder if you've met my foster father?"
                # talk:33401112:"If you haven't already, I advise you introduce yourself."
                # talk:33401113:"Father is leader of the Roundtable."
                # talk:33401114:"I'm sure talking to him will be worth your while."
                assert t334001000_x30(text3=33401110, mode5=1)
            """State 11"""
            SetEventFlag(11109906, FlagState.On)
        else:
            """State 20"""
            # talk:33401200:"It's about time I headed off."
            # talk:33401201:"I'll see you again, warrior, should the fates deign it."
            assert t334001000_x30(text3=33401200, mode5=1)
            """State 12"""
            SetEventFlag(11109909, FlagState.On)
        """State 4"""
        ClearPreviousMenuSelection()
        ClearTalkListData()
        """State 9"""
        # goods:8164:Seluvis's Potion
        if ComparePlayerInventoryNumber(ItemType.Goods, 8164, CompareType.GreaterOrEqual, 1, False) and not GetEventFlag(11109908):
            """State 5"""
            # action:23341000:"Give Seluvis's Potion"
            AddTalkListData(1, 23341000, -1)
            # action:23341003:"Leave"
            AddTalkListData(2, 23341003, -1)
            """State 6"""
            OpenConversationChoicesMenu(0)
            assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 7"""
            if GetTalkListEntryResult() == 1:
                """State 19"""
                # talk:33402000:"Is that some kind of medicine?"
                # talk:33402001:"One that affects the heart, I'd wager."
                # talk:33402002:"If it's what I think, I have no need of it."
                # talk:33402003:"I am a warrior."
                # talk:33402004:"I need no external aid."
                # talk:33402005:"Not to brave the horrors of battle. Nor to bolster my resolve."
                assert t334001000_x30(text3=33402000, mode5=1)
                """State 10"""
                SetEventFlag(11109908, FlagState.On)
            else:
                """State 8"""
                pass
        else:
            pass
    elif GetEventFlag(10009705) and GetEventFlag(9101) and GetEventFlag(10009707):
        """State 14"""
        # talk:33401000:"You again..."
        # talk:33401001:"I thought you'd receive a summons to the Roundtable."
        # talk:33401002:"Nepheli Loux. We met at Stormveil."
        # talk:33401003:"I'm glad to see you here. I have something for you."
        # talk:33401004:"I found it in Godrick's grafting grounds."
        # talk:33401005:"You defeated him. You should have it."
        # talk:33401006:"Make good use of it."
        # talk:33401007:"I don't intend to make a habit of scavenging corpses."
        assert t334001000_x30(text3=33401000, mode5=1)
        """State 21"""
        Label('L0')
        # lot:104200:Arsenal Charm
        assert t334001000_x3(lot1=104200)
        """State 3"""
        Label('L1')
        SetEventFlag(11109905, FlagState.On)
    elif GetEventFlag(10009705) and GetEventFlag(9101) and not GetEventFlag(10009707):
        """State 15"""
        # talk:33401010:"You again..."
        # talk:33401011:"I thought you'd receive a summons to the Roundtable."
        # talk:33401012:"Nepheli Loux. We met at Stormveil."
        # talk:33401013:"I'm glad to see you here. I have something for you."
        # talk:33401014:"I found it in Godrick's grafting grounds."
        # talk:33401015:"You were the one to defeat him, I would hazard?"
        # talk:33401016:"Make good use of it."
        # talk:33401017:"I don't intend to make a habit of scavenging corpses."
        assert t334001000_x30(text3=33401010, mode5=1)
        Goto('L0')
    elif GetEventFlag(10009705) and not GetEventFlag(9101):
        """State 16"""
        # talk:33401800:"You again..."
        # talk:33401801:"You received a summons to the Roundtable?"
        # talk:33401802:"Nepheli Loux. We met at Stormveil."
        # talk:33401803:"The pleasure's mine, as a fellow Tarnished, guided by grace to the Roundtable Hold."
        assert t334001000_x30(text3=33401800, mode5=1)
        Goto('L1')
    else:
        """State 17"""
        # talk:33401900:"Oh, hello."
        # talk:33401901:"I've not seen you here before."
        # talk:33401902:"I am Nepheli Loux. Warrior."
        # talk:33401903:"Here by decree of my father."
        # talk:33401904:"The pleasure's mine, as a fellow Tarnished, guided by grace to the Roundtable Hold."
        assert t334001000_x30(text3=33401900, mode5=1)
        Goto('L1')
    """State 23"""
    return 0

def t334001000_x51():
    """State 0,1"""
    if not GetEventFlag(1034429205):
        """State 4"""
        # talk:33403000:"Oh, it's you..."
        # talk:33403001:"Well, what do you make of it? What's happened to this village?"
        # talk:33403002:"I witnessed a sight much the same, in my infancy."
        # talk:33403003:"The oppression of the weak. Murder and pillage unchecked."
        # talk:33403004:"A waking nightmare, made by men."
        assert t334001000_x30(text3=33403000, mode5=1)
        """State 2"""
        SetEventFlag(1034429205, FlagState.On)
        """State 3"""
        SetEventFlag(1034429209, FlagState.On)
    else:
        """State 5"""
        # talk:33403100:"But this time, I'm a woman grown."
        # talk:33403101:"And though the suffering cannot be undone, I can still mete out justice."
        # talk:33403102:"Justice to the oppressors."
        # talk:33403103:"Let the scars I carve remind them. I am Nepheli Loux. Warrior."
        assert t334001000_x30(text3=33403100, mode5=1)
    """State 6"""
    return 0

def t334001000_x52():
    """State 0,9"""
    # talk:33404000:"Ah, you..."
    # talk:33404001:"Please, leave me be."
    # talk:33404002:"It's pathetic, I know, but I...need to think."
    assert t334001000_x30(text3=33404000, mode5=1)
    """State 8"""
    SetEventFlag(11109923, FlagState.On)
    """State 1"""
    ClearPreviousMenuSelection()
    ClearTalkListData()
    """State 6"""
    if GetEventFlag(11109678):
        """State 2"""
        # action:23341002:"I heard from Gideon"
        AddTalkListData(1, 23341002, -1)
        # action:23341003:"Leave"
        AddTalkListData(2, 23341003, -1)
        """State 3"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 10"""
            # talk:33404100:"...So you know already, do you?"
            # talk:33404101:"Right. It's true. My father cast me out."
            # talk:33404102:"For indulging my emotions. Forgetting the mission. Punishment for offing his pawns."
            # talk:33404103:"Father...rather, Lord Gideon has offered me guidance all my life."
            # talk:33404104:"I would have done anything for him, to place him on the throne of Elden Lord."
            # talk:33404105:"And yet I... Though it was not my intent..."
            # talk:33404106:"I betrayed him..."
            assert t334001000_x30(text3=33404100, mode5=1)
            """State 7"""
            SetEventFlag(11109916, FlagState.On)
        else:
            """State 5"""
            pass
    else:
        pass
    """State 11"""
    return 0

def t334001000_x53():
    """State 0,8"""
    if not GetEventFlag(11109917):
        """State 13"""
        # talk:33404200:"I...can no longer trust in father..."
        # talk:33404201:"To think he'd order his men to enact such tragedy..."
        # talk:33404202:"Where is the justice he purports, in that?"
        # talk:33404203:"He once told me that if he became Elden Lord,"
        # talk:33404204:"he would never allow the downtrodden to be cheated ever again."
        # talk:33404205:"Was he simply lying to me?"
        assert t334001000_x30(text3=33404200, mode5=1)
        """State 9"""
        SetEventFlag(11109917, FlagState.On)
    else:
        """State 14"""
        # talk:33404300:"No, no, no..."
        # talk:33404301:"How could I say that?"
        # talk:33404302:"Father has always given me his guidance..."
        # talk:33404303:"And now...I've lost it..."
        # talk:33404304:"..."
        assert t334001000_x30(text3=33404300, mode5=1)
        """State 1"""
        ClearPreviousMenuSelection()
        ClearTalkListData()
        """State 6"""
        # goods:8164:Seluvis's Potion
        # goods:8194:The Stormhawk King
        if (ComparePlayerInventoryNumber(ItemType.Goods, 8164, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            8194, CompareType.GreaterOrEqual, 1, False)):
            """State 2"""
            # goods:8164:Seluvis's Potion
            # action:23341000:"Give Seluvis's Potion"
            AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, 8164, CompareType.GreaterOrEqual, 1, False) and not GetEventFlag(3569),
                              1, 23341000, -1)
            # goods:8194:The Stormhawk King
            # action:23341001:"Give the Stormhawk King"
            AddTalkListDataIf((ComparePlayerInventoryNumber(ItemType.Goods, 8194, CompareType.GreaterOrEqual, 1, False) and GetEventFlag(3708)) or (ComparePlayerInventoryNumber(ItemType.Goods, 8194, CompareType.GreaterOrEqual, 1, False) and GetEventFlag(3709)),
                              2, 23341001, -1)
            # action:23341003:"Leave"
            AddTalkListData(3, 23341003, -1)
            """State 3"""
            OpenConversationChoicesMenu(0)
            assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 4"""
            if GetTalkListEntryResult() == 1:
                """State 15"""
                # talk:33405000:"Medicine, is it?"
                # talk:33405001:"Fine. I'll take a dose. Perhaps it'll do me some good."
                # talk:33405002:"..."
                assert t334001000_x30(text3=33405000, mode5=1)
                """State 7"""
                SetEventFlag(11109919, FlagState.On)
                """State 11"""
                # goods:8164:Seluvis's Potion
                PlayerEquipmentQuantityChange(ItemType.Goods, 8164, -1)
                assert GetWhetherChrEventAnimHasEnded(11100781)
                """State 17"""
                # talk:33405010:"It's very sweet...isn't it..."
                # talk:33405011:"And very...very..."
                # talk:33405012:"..."
                assert t334001000_x30(text3=33405010, mode5=1)
            elif GetTalkListEntryResult() == 2:
                """State 16"""
                # talk:33406000:"Is that ash?"
                # talk:33406001:"I can smell the ancient storm in it..."
                # talk:33406002:"My thanks. I'll gladly take it."
                assert t334001000_x30(text3=33406000, mode5=1)
                """State 10"""
                SetEventFlag(11109921, FlagState.On)
                """State 12"""
                # goods:8194:The Stormhawk King
                PlayerEquipmentQuantityChange(ItemType.Goods, 8194, -1)
            else:
                """State 5"""
                pass
        else:
            pass
    """State 18"""
    return 0

def t334001000_x54():
    """State 0,1"""
    if not GetEventFlag(11109922):
        """State 3"""
        # talk:33406100:"I'm...not like Roderika."
        # talk:33406101:"I don't feel the presence of spirits, let alone see them."
        # talk:33406102:"Still, this ash..."
        # talk:33406103:"It reminds me of my first hawk."
        # talk:33406104:"Thank you."
        assert t334001000_x30(text3=33406100, mode5=1)
        """State 2"""
        SetEventFlag(11109922, FlagState.On)
    else:
        """State 4"""
        # talk:33406200:"In this ash, I can smell the ancient storm."
        # talk:33406201:"It reminds me of my first hawk."
        assert t334001000_x30(text3=33406200, mode5=1)
    """State 5"""
    return 0

def t334001000_x55():
    """State 0,1"""
    if not GetEventFlag(10009715):
        """State 5"""
        # talk:33407000:"It's been some time."
        # talk:33407001:"I must thank you, for your aid."
        # talk:33407002:"I told father I would be with him no longer."
        # talk:33407003:"I remembered the vow I took when I first became a warrior, so many moons ago."
        # talk:33407004:"This land is much like the one from which I hail."
        # talk:33407005:"I will call upon the storm, to drive away the foulness that has settled on the winds."
        assert t334001000_x30(text3=33407000, mode5=1)
        """State 3"""
        SetEventFlag(10009715, FlagState.On)
    elif not GetEventFlag(10009716):
        """State 6"""
        # talk:33407100:"Again, I am Nepheli Loux. Warrior."
        # talk:33407101:"Some call me by the title of Lady, but I remain the same woman underneath."
        # talk:33407102:"Though I have now abandoned my former guidance."
        # talk:33407103:"I cannot express how much you've helped me."
        assert t334001000_x30(text3=33407100, mode5=1)
        """State 9"""
        # lot:104220:Ancient Dragon Smithing Stone
        assert t334001000_x3(lot1=104220)
        """State 2"""
        SetEventFlag(10009716, FlagState.On)
        """State 10"""
        # talk:33407110:"Should you become Elden Lord."
        # talk:33407111:"I would gladly lighten your burden."
        assert t334001000_x30(text3=33407110, mode5=1)
    elif not GetEventFlag(10009717):
        """State 7"""
        # talk:33407200:"Farewell, fellow warrior."
        # talk:33407201:"I will remain, to summon the storm."
        # talk:33407202:"But your guidance, and your fight..."
        # talk:33407203:"Surely lie elsewhere."
        assert t334001000_x30(text3=33407200, mode5=1)
        """State 4"""
        SetEventFlag(10009717, FlagState.On)
    else:
        """State 8"""
        # talk:33407300:"I will remain, to summon the storm."
        # talk:33407301:"But your guidance, and your fight..."
        # talk:33407302:"Surely lie elsewhere."
        assert t334001000_x30(text3=33407300, mode5=1)
    """State 11"""
    return 0

