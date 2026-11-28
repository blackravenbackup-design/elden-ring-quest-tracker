# -*- coding: utf-8 -*-
def t403006100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t403006100_x6(flag11=4263, flag12=4261, flag13=4262, val3=5, val4=10, val5=12, val6=10, val7=12, actionbutton1=6000,
                  flag14=6000, flag15=6001, flag16=6000, flag17=6000, flag18=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1)
    Quit()

def t403006100_1000():
    """State 0,2,3"""
    assert t403006100_x42()
    """State 1"""
    EndMachine(1000)
    Quit()

def t403006100_1001():
    """State 0,2,3"""
    assert t403006100_x43()
    """State 1"""
    EndMachine(1001)
    Quit()

def t403006100_1101():
    """State 0,2,3"""
    assert t403006100_x44()
    """State 1"""
    EndMachine(1101)
    Quit()

def t403006100_1102():
    """State 0,2,3"""
    t403006100_x45()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t403006100_1103():
    """State 0,2,3"""
    assert t403006100_x46()
    """State 1"""
    EndMachine(1103)
    Quit()

def t403006100_2000():
    """State 0,2,3"""
    assert t403006100_x47()
    """State 1"""
    EndMachine(2000)
    Quit()

def t403006100_x0(actionbutton1=6000, flag15=6001, flag19=6000, flag20=6000, flag21=6000, flag22=6000, flag14=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag15) or GetEventFlag(flag19) or GetEventFlag(flag20) or GetEventFlag(flag21) or
                GetEventFlag(flag22))
        """State 4"""
        assert not GetEventFlag(flag14)
        """State 2"""
        if (GetEventFlag(flag14) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag15) and not GetEventFlag(flag19) and not GetEventFlag(flag20)
            and not GetEventFlag(flag21) and not GetEventFlag(flag22))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t403006100_x1():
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

def t403006100_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t403006100_x3(lot1=107100):
    """State 0,1"""
    # lot:107100:Igon's Furled Finger
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t403006100_x4(val4=10, val5=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val4 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t403006100_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t403006100_x1()
    else:
        """State 4,7"""
        call = t403006100_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t403006100_x1()
    """State 9"""
    return 0

def t403006100_x5():
    """State 0,1"""
    assert t403006100_x1()
    """State 2"""
    return 0

def t403006100_x6(flag11=4263, flag12=4261, flag13=4262, val3=5, val4=10, val5=12, val6=10, val7=12, actionbutton1=6000,
                  flag14=6000, flag15=6001, flag16=6000, flag17=6000, flag18=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t403006100_x23(flag11=flag11, flag12=flag12, flag13=flag13, val3=val3, val4=val4, val5=val5, val6=val6,
                              val7=val7, actionbutton1=actionbutton1, flag14=flag14, flag15=flag15, flag16=flag16,
                              flag17=flag17, flag18=flag18, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t403006100_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t403006100_x7(val3=5, val4=10, val5=12, val6=10, val7=12, actionbutton1=6000, flag14=6000, flag15=6001, flag16=6000,
                  flag17=6000, flag18=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t403006100_x10(actionbutton1=actionbutton1, flag14=flag14, flag15=flag15, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t403006100_x14(val3=val3, z1=z1)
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
        elif GetEventFlag(flag18):
            Goto('L0')
        elif GetEventFlag(flag16) and not GetEventFlag(flag17) and GetDistanceToPlayer() < val6:
            """State 5"""
            call = t403006100_x16(val7=val7)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val7 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t403006100_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t403006100_x12(val4=val4, val5=val5)
    """Unused"""
    """State 7"""
    return 0

def t403006100_x8(val4=10, val5=12):
    """State 0,1"""
    call = t403006100_x18(val4=val4, val5=val5)
    assert IsPlayerDead()
    """State 2"""
    t403006100_x4(val4=val4, val5=val5)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t403006100_x9(flag11=4263, val4=10, val5=12):
    """State 0,8"""
    assert t403006100_x36()
    """State 1"""
    if GetEventFlag(flag11):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val4:
            """State 4,6"""
            call = t403006100_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t403006100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t403006100_x10(actionbutton1=6000, flag14=6000, flag15=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t403006100_x11(machine1=2000, val8=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t403006100_x0(actionbutton1=actionbutton1, flag15=flag15, flag19=6000, flag20=6000, flag21=6000,
                flag22=6000, flag14=flag14))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t403006100_x11(machine1=_, val8=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val8
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t403006100_x12(val4=10, val5=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t403006100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val4:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t403006100_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t403006100_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t403006100_x13():
    """State 0,1"""
    assert t403006100_x11(machine1=1101, val8=1101)
    """State 2"""
    return 0

def t403006100_x14(val3=5, z1=1):
    """State 0,2"""
    assert t403006100_x24()
    """State 1"""
    call = t403006100_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t403006100_x26()
    """State 4"""
    return 0

def t403006100_x15():
    """State 0,1"""
    assert t403006100_x11(machine1=1000, val8=1000)
    """State 2"""
    return 0

def t403006100_x16(val7=12):
    """State 0,1"""
    call = t403006100_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val7 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t403006100_x27()
    """State 3"""
    return 0

def t403006100_x17():
    """State 0,1"""
    assert t403006100_x11(machine1=1100, val8=1100)
    """State 2"""
    return 0

def t403006100_x18(val4=10, val5=12):
    """State 0,5"""
    assert t403006100_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val4
        """State 3"""
        call = t403006100_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t403006100_x29()
    """Unused"""
    """State 6"""
    return 0

def t403006100_x19():
    """State 0,2"""
    call = t403006100_x11(machine1=1102, val8=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t403006100_x20():
    """State 0,1"""
    assert t403006100_x11(machine1=1001, val8=1001)
    """State 2"""
    return 0

def t403006100_x21():
    """State 0,1"""
    assert t403006100_x11(machine1=1103, val8=1103)
    """State 2"""
    return 0

def t403006100_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t403006100_x23(flag11=4263, flag12=4261, flag13=4262, val3=5, val4=10, val5=12, val6=10, val7=12, actionbutton1=6000,
                   flag14=6000, flag15=6001, flag16=6000, flag17=6000, flag18=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t403006100_x7(val3=val3, val4=val4, val5=val5, val6=val6, val7=val7, actionbutton1=actionbutton1,
                             flag14=flag14, flag15=flag15, flag16=flag16, flag17=flag17, flag18=flag18, z1=z1,
                             z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag11):
            """State 3"""
            Label('L0')
            call = t403006100_x9(flag11=flag11, val4=val4, val5=val5)
            if not CheckSelfDeath() and not GetEventFlag(flag11):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag12) or GetEventFlag(flag13):
            """State 2"""
            call = t403006100_x8(val4=val4, val5=val5)
            if CheckSelfDeath() or GetEventFlag(flag11):
                Goto('L0')
            elif not GetEventFlag(flag12) and not GetEventFlag(flag13):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t403006100_x35() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t403006100_x24():
    """State 0,1"""
    assert t403006100_x25()
    """State 2"""
    return 0

def t403006100_x25():
    """State 0,1"""
    assert t403006100_x11(machine1=1104, val8=1104)
    """State 2"""
    return 0

def t403006100_x26():
    """State 0,1"""
    call = t403006100_x11(machine1=1201, val8=1201)
    if call.Get() == 1:
        """State 2"""
        assert t403006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t403006100_x27():
    """State 0,1"""
    call = t403006100_x11(machine1=1300, val8=1300)
    if call.Get() == 1:
        """State 2"""
        assert t403006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t403006100_x28():
    """State 0,1"""
    call = t403006100_x11(machine1=1301, val8=1301)
    if call.Get() == 1:
        """State 2"""
        assert t403006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t403006100_x29():
    """State 0,1"""
    call = t403006100_x11(machine1=1302, val8=1302)
    if call.Get() == 1:
        """State 2"""
        assert t403006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t403006100_x30(text5=_, flag9=_, mode5=1):
    """State 0,5"""
    assert t403006100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text5, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode5 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 6"""
    return 0

def t403006100_x31(text3=_, flag7=_, mode4=1):
    """State 0,5"""
    assert t403006100_x33() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag7, FlagState.On)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t403006100_x32(text1=_, mode3=1):
    """State 0,4"""
    assert t403006100_x33() and CheckSpecificPersonTalkHasEnded(0)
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

def t403006100_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t403006100_x34():
    """State 0,1"""
    assert t403006100_x11(machine1=1002, val8=1002)
    """State 2"""
    return 0

def t403006100_x35():
    """State 0,1"""
    assert t403006100_x1()
    """State 2"""
    return 0

def t403006100_x36():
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

def t403006100_x37(flag9=2048429208, flag10=2048429209, text5=103011001, text6=103012000):
    """State 0,1"""
    if not GetEventFlag(flag9):
        """State 2,4"""
        assert t403006100_x30(text5=text5, flag9=flag9, mode5=1)
    else:
        """State 3,5"""
        assert t403006100_x30(text5=text6, flag9=flag10, mode5=1)
    """State 6"""
    return 0

def t403006100_x38(flag8=_, text4=_):
    """State 0,1"""
    if not GetEventFlag(flag8):
        """State 4"""
        assert t403006100_x31(text3=text4, flag7=flag8, mode4=1)
    else:
        """State 3"""
        pass
    """State 2"""
    Quit()
    """Unused"""
    """State 5"""
    return 0

def t403006100_x39(text1=_, flag1=_):
    """State 0,2"""
    call = t403006100_x40(text1=text1, flag1=flag1)
    if call.Done():
        pass
    elif GetDistanceToPlayer() > 10.1:
        """State 3"""
        assert t403006100_x33()
        """State 1"""
        SetEventFlag(flag1, FlagState.On)
    """State 4"""
    return 0

def t403006100_x40(text1=_, flag1=_):
    """State 0,1,4"""
    assert t403006100_x32(text1=text1, mode3=1)
    """State 2"""
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    SetEventFlag(flag1, FlagState.On)
    """State 5"""
    return 0

def t403006100_x41(flag4=2048422705, flag5=2048422706):
    """State 0,1"""
    SetEventFlag(flag5, FlagState.On)
    """State 2"""
    SetEventFlag(flag4, FlagState.Off)
    """State 3"""
    return 0

def t403006100_x42():
    """State 0,1"""
    if GetEventFlag(4265):
        """State 2,4"""
        def WhilePaused():
            RequestAnimationIf(GetEventFlag(2048422703), 90300, -1)
            RequestAnimationIf(GetEventFlag(2048422704), 90305, -1)
        assert t403006100_x50()
    elif GetEventFlag(4267):
        """State 3,5"""
        def WhilePaused():
            RequestAnimation(90310, -1)
        assert t403006100_x51()
    """State 6"""
    return 0

def t403006100_x43():
    """State 0,1"""
    if GetEventFlag(4265):
        """State 2,7"""
        # talk:103140000:"Bayle! O terror incarnate!"
        # talk:103140001:"There is life in me yet!"
        assert t403006100_x32(text1=103140000, mode3=1)
    elif GetEventFlag(4267):
        """State 3,4"""
        if not GetEventFlag(2052409209):
            """State 5,8"""
            # talk:103190000:"You are no drake warrior."
            # talk:103190001:"I fear ye not."
            assert t403006100_x32(text1=103190000, mode3=1)
        else:
            """State 6,9"""
            # talk:103220000:"Why did I entrust this fool..."
            # talk:103220001:"with my finger. With my soul?"
            assert t403006100_x32(text1=103220000, mode3=1)
    """State 10"""
    return 0

def t403006100_x44():
    """State 0,1"""
    if GetEventFlag(4265):
        """State 2,9"""
        # talk:103120000:"Oof!"
        # talk:103121000:"Pain!"
        assert t403006100_x55(text1=103120000, flag1=2048422701, flag2=2048422702, text2=103121000)
    elif GetEventFlag(4267):
        """State 3,5"""
        if not GetEventFlag(2052409209):
            """State 6,8"""
            assert t403006100_x54()
        else:
            """State 7,10"""
            # talk:103210000:"Urgh!"
            # talk:103211000:"Ahh, behold!"
            # talk:103211001:"My soul! The soul of a drake warrior!"
            assert t403006100_x55(text1=103210000, flag1=2052402701, flag2=2052402702, text2=103211000)
    else:
        """State 4"""
        pass
    """State 11"""
    return 0

def t403006100_x45():
    """State 0,1"""
    if GetEventFlag(4265):
        """State 2,5,6"""
        # talk:103130000:"The exquisite pain!"
        # talk:103130001:"Graaaaaargh!"
        t403006100_x38(flag8=2048429202, text4=103130000)
        def WhilePaused():
            GiveSpEffectToSelf(9610)
        Quit()
    elif GetEventFlag(4267):
        """State 3,7"""
        # talk:103180000:"Is this some manner of trial?"
        # talk:103180001:"To divine the mettle of my soul! Whether it befits a drake warrior?!"
        t403006100_x38(flag8=2052409202, text4=103180000)
        def WhilePaused():
            GiveSpEffectToSelf(9610)
        Quit()
    else:
        """State 4"""
        Quit()
    """Unused"""
    """State 8"""
    return 0

def t403006100_x46():
    """State 0,1"""
    if GetEventFlag(4265):
        """State 2,8"""
        # talk:103150000:"Bayle, terror incarnate."
        # talk:103150001:"Your time will come..."
        assert t403006100_x32(text1=103150000, mode3=1)
    elif GetEventFlag(4267):
        """State 3,5"""
        if not GetEventFlag(2052409209):
            """State 6,9"""
            # talk:103200000:"Face Bayle the Dread, and when you do..."
            # talk:103200001:"Summon me. Summon my soul."
            assert t403006100_x32(text1=103200000, mode3=1)
        else:
            """State 7,10"""
            # talk:103230000:"Did ye witness...?"
            # talk:103230001:"My soul. The soul of a drake warrior...?"
            assert t403006100_x32(text1=103230000, mode3=1)
    else:
        """State 4"""
        pass
    """State 11"""
    return 0

def t403006100_x47():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(4265):
            """State 2,4"""
            if not GetEventFlag(2048422709):
                pass
            else:
                """State 5"""
                SetEventFlag(2048422709, FlagState.Off)
                assert GetCurrentStateElapsedTime() > 3
            """State 6,8"""
            call = t403006100_x48()
            if call.Done():
                break
            elif not GetEventFlag(4265):
                pass
        elif GetEventFlag(4267):
            """State 3,7"""
            assert GetCurrentStateElapsedTime() > 0.1
            """State 9"""
            call = t403006100_x53()
            if call.Done():
                break
            elif not GetEventFlag(4267):
                pass
    """State 10"""
    return 0

def t403006100_x48():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(2048422703):
            """State 2,4"""
            # talk:103010000:"O-Oh... Ohh..."
            # talk:103010001:"O-Ohh! Ohhhhhh!"
            # talk:103010002:"The pain... The pain!"
            # talk:103010003:"My arms! My legs! Each lies a bloody ruin!"
            # talk:103010004:"Ah... A-Aaaaaargh!"
            # talk:103010005:"The pain... The exquisite pain..."
            call = t403006100_x52(flag3=2048422707, flag4=2048422705, flag5=2048422706, val1=60, flag6=-1, text3=103010000,
                                  flag7=2048429210, val2=69)
            def WhilePaused():
                GiveSpEffectToSelf(9625)
            if call.Done():
                break
            elif not GetEventFlag(2048422703):
                pass
        elif GetEventFlag(2048422704):
            """State 3,5"""
            # talk:103020000:"Please, no more."
            # talk:103020001:"I am sorry. I repent!"
            # talk:103020002:"Come no closer. Oh, the horror."
            # talk:103020003:"Please, savage me no further."
            # talk:103020004:"O-Oh... Oh..."
            call = t403006100_x52(flag3=2048422708, flag4=2048422705, flag5=2048422706, val1=60, flag6=-1, text3=103020000,
                                  flag7=2048429211, val2=69)
            def WhilePaused():
                GiveSpEffectToSelf(9625)
            if call.Done():
                break
            elif not GetEventFlag(2048422704):
                pass
    """State 6"""
    return 0

def t403006100_x49():
    """State 0,1"""
    SetEventFlag(2048429219, FlagState.On)
    """State 3"""
    # talk:103050000:"Heh heh heh, ha ha ha!"
    # talk:103050001:"Ah ha ha ha!"
    # talk:103050002:"What a sight! A warrior true, if ever one there was!"
    # talk:103050003:"A fellow drake warrior!"
    # talk:103050004:"Igon, piteous Igon, do you not remember?"
    # talk:103050005:"Conjure your past! How once you were!"
    # talk:103050006:"When fear was yet foreign to ye!"
    # talk:103050007:"Heh heh... Ha ha ha!"
    call = t403006100_x31(text3=103050000, flag7=2052409206, mode4=1)
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    if call.Done() and CheckSpecificPersonTalkHasEnded(0):
        pass
    elif GetDistanceToPlayer() > 199:
        """State 2,4"""
        assert t403006100_x33()
    """State 5"""
    return 0

def t403006100_x50():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(2048422703):
            """State 2,7"""
            # talk:103011001:"Bayle! Vile Bayle!"
            # talk:103011002:"O terror incarnate!"
            # talk:103011003:"There is life in me yet!"
            # talk:103011004:"I will soon feast upon your heart!"
            # talk:103011005:"Mark my words! You too shall know fear!"
            # talk:103011006:"Uaaaaargh!"
            # talk:103012000:"O-Oh...the pain..."
            # talk:103012001:"The exquisite pain..."
            call = t403006100_x37(flag9=2048429208, flag10=2048429209, text5=103011001, text6=103012000)
            if call.Done():
                break
            elif not GetEventFlag(2048422703):
                continue
        elif GetEventFlag(2048422704):
            """State 3,6"""
            # talk:103021000:"Please, no more..."
            # talk:103021001:"Spare me your cruelty..."
            # talk:103021002:"O-Oh... Oh..."
            call = t403006100_x30(text5=103021000, flag9=2048429220, mode5=1)
            if call.Done():
                """State 4"""
                SetEventFlag(2048422708, FlagState.On)
            elif not GetEventFlag(2048422704):
                continue
        """State 8"""
        Label('L0')
        return 0
    """State 5"""
    SetEventFlag(2048422707, FlagState.On)
    Goto('L0')

def t403006100_x51():
    """State 0,1"""
    if not GetEventFlag(2052409207):
        """State 2,6"""
        SetEventFlag(2052402707, FlagState.On)
        """State 7"""
        # talk:103060000:"Ahh, drake warrior, dear friend."
        # talk:103060001:"Grant me this one wish."
        # talk:103060002:"Take this finger. My finger."
        # talk:103060003:"Scale the jagged peak. Face Bayle the Dread. And when you do..."
        # talk:103060004:"Summon me. Summon my soul."
        # talk:103060005:"My limbs are limbs no more. My heart is twice-over filled with fear."
        # talk:103060006:"But a drake warrior I remain."
        # talk:103060007:"And my soul yet lies on the mountain."
        assert t403006100_x30(text5=103060000, flag9=2052409207, mode5=1)
        """State 3"""
        SetEventFlag(2052409209, FlagState.On)
        """State 5"""
        SetEventFlag(2052409205, FlagState.On)
        """State 8"""
        # lot:107100:Igon's Furled Finger
        assert t403006100_x3(lot1=107100)
    else:
        """State 4,9"""
        # talk:103061000:"Proud drake warrior, I beg of you."
        # talk:103061001:"Scale the jagged peak. Face Bayle the Dread. And when you do..."
        # talk:103061002:"Summon me. Summon my soul."
        assert t403006100_x30(text5=103061000, flag9=2052409208, mode5=1)
    """State 10"""
    return 0

def t403006100_x52(flag3=_, flag4=2048422705, flag5=2048422706, val1=60, flag6=-1, text3=_, flag7=_, val2=69):
    """State 0"""
    while True:
        """State 7"""
        # actionbutton:6000:"Talk"
        call = t403006100_x0(actionbutton1=6000, flag15=6001, flag19=6000, flag20=6000, flag21=6000, flag22=6000,
                             flag14=6000)
        if call.Done():
            break
        elif (not GetEventFlag(flag3) and not GetEventFlag(flag4) and not GetEventFlag(flag5) and GetDistanceToPlayer()
              < val1):
            """State 1"""
            pass
        elif not GetEventFlag(flag3) and not GetEventFlag(flag4) and not GetEventFlag(flag5) and GetEventFlag(flag6):
            """State 3"""
            pass
        elif not GetEventFlag(flag3) and GetEventFlag(flag4) and not GetEventFlag(flag5) and CheckSpecificPersonTalkHasEnded(0):
            """State 4,8"""
            assert t403006100_x41(flag4=flag4, flag5=flag5)
            continue
        elif (not GetEventFlag(flag3) and GetEventFlag(flag4) and not GetEventFlag(flag5) and GetDistanceToPlayer()
              > val2):
            """State 6,10"""
            assert t403006100_x33()
            """State 11"""
            assert t403006100_x41(flag4=flag4, flag5=flag5)
            continue
        """State 2,5"""
        SetEventFlag(flag4, FlagState.On)
        """State 9"""
        assert t403006100_x31(text3=text3, flag7=flag7, mode4=1)
    """State 12"""
    return 0

def t403006100_x53():
    """State 0"""
    while True:
        """State 7"""
        # actionbutton:6000:"Talk"
        call = t403006100_x0(actionbutton1=6000, flag15=6001, flag19=6000, flag20=6000, flag21=6000, flag22=6000,
                             flag14=6000)
        if call.Done():
            break
        elif (not GetEventFlag(2052409206) and GetDistanceToPlayer() < 150 and GetEntityID() > 2052400700 and GetEntityID()
              < 2052400700):
            """State 8"""
            def WhilePaused():
                GiveSpEffectToSelf(9620)
            assert t403006100_x49()
        elif (GetEventFlag(2052402705) and GetDistanceToPlayer() < 150 and not GetEventFlag(2052409209) and not
              GetEventFlag(2052409207) and CheckSpecificPersonTalkHasEnded(0)):
            """State 3"""
            assert GetCurrentStateElapsedFrames() > 1
            """State 4"""
            SetEventFlag(2052402705, FlagState.Off)
            """State 10"""
            # talk:103170000:"Hah... Hah..."
            # talk:103170001:"...Drake warrior, dear friend."
            # talk:103170002:"Grant me this...one wish."
            # talk:103170003:"Take this finger. My finger."
            # talk:103170004:"Scale the jagged peak. Face Bayle the Dread. And when you do..."
            # talk:103170005:"Summon me. Summon my soul."
            # talk:103170006:"My limbs are limbs no more. My heart is twice-over filled with fear."
            # talk:103170007:"But a drake warrior I remain."
            # talk:103170008:"And my soul yet lies on the mountain."
            assert t403006100_x32(text1=103170000, mode3=1)
            """State 6"""
            assert CheckSpecificPersonTalkHasEnded(0) and GetCurrentStateElapsedFrames() > 1
            """State 5"""
            SetEventFlag(2052409207, FlagState.On)
            """State 1"""
            SetEventFlag(2052409209, FlagState.On)
            """State 2"""
            SetEventFlag(2052409205, FlagState.On)
            """State 9"""
            # lot:107100:Igon's Furled Finger
            assert t403006100_x3(lot1=107100)
    """State 11"""
    return 0

def t403006100_x54():
    """State 0,1"""
    if not GetEventFlag(2052402701):
        """State 2,5"""
        SetEventFlag(2052402703, FlagState.On)
        """State 8"""
        # talk:103160000:"Oof!"
        assert t403006100_x39(text1=103160000, flag1=2052402701)
    elif not GetEventFlag(2052402702):
        """State 3,6"""
        SetEventFlag(2052402703, FlagState.On)
        """State 7"""
        SetEventFlag(2052402706, FlagState.On)
        """State 9"""
        # talk:103161000:"Drake warrior, hear me out!"
        # talk:103161001:"I have but one wish!"
        assert t403006100_x39(text1=103161000, flag1=2052402702)
    else:
        """State 4"""
        pass
    """State 10"""
    return 0

def t403006100_x55(text1=_, flag1=_, flag2=_, text2=_):
    """State 0,1"""
    if not GetEventFlag(flag1):
        """State 2,5"""
        assert t403006100_x39(text1=text1, flag1=flag1)
    elif not GetEventFlag(flag2):
        """State 3,6"""
        assert t403006100_x39(text1=text2, flag1=flag2)
    else:
        """State 4"""
        pass
    """State 7"""
    return 0

