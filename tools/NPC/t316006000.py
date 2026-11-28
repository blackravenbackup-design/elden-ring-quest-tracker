# -*- coding: utf-8 -*-
def t316006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t316006000_x6(flag1=3463, flag2=3461, flag3=3462, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t316006000_1000():
    """State 0,2,3"""
    assert t316006000_x38()
    """State 1"""
    EndMachine(1000)
    Quit()

def t316006000_1101():
    """State 0,2,3"""
    assert t316006000_x39()
    """State 1"""
    EndMachine(1101)
    Quit()

def t316006000_1102():
    """State 0,2"""
    t316006000_x40()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t316006000_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag4=6000):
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

def t316006000_x1():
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

def t316006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t316006000_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t316006000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t316006000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t316006000_x1()
    else:
        """State 4,7"""
        call = t316006000_x35()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t316006000_x1()
    """State 9"""
    return 0

def t316006000_x5():
    """State 0,1"""
    assert t316006000_x1()
    """State 2"""
    return 0

def t316006000_x6(flag1=3463, flag2=3461, flag3=3462, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t316006000_x23(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t316006000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t316006000_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t316006000_x10(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t316006000_x14(val1=val1, z1=z1)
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
            call = t316006000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t316006000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t316006000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t316006000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t316006000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t316006000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t316006000_x9(flag1=3463, val2=10, val3=12):
    """State 0,8"""
    assert t316006000_x37()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t316006000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t316006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t316006000_x10(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t316006000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t316006000_x0(actionbutton1=actionbutton1, flag5=flag5, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t316006000_x11(machine1=_, val6=_):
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

def t316006000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t316006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t316006000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t316006000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t316006000_x13():
    """State 0,1"""
    assert t316006000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t316006000_x14(val1=5, z1=1):
    """State 0,2"""
    assert t316006000_x24()
    """State 1"""
    call = t316006000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t316006000_x26()
    """State 4"""
    return 0

def t316006000_x15():
    """State 0,1"""
    assert t316006000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t316006000_x16(val5=12):
    """State 0,1"""
    call = t316006000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t316006000_x27()
    """State 3"""
    return 0

def t316006000_x17():
    """State 0,1"""
    assert t316006000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t316006000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t316006000_x37()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t316006000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t316006000_x29()
    """Unused"""
    """State 6"""
    return 0

def t316006000_x19():
    """State 0,2"""
    call = t316006000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t316006000_x20():
    """State 0,1"""
    assert t316006000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t316006000_x21():
    """State 0,1"""
    assert t316006000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t316006000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t316006000_x23(flag1=3463, flag2=3461, flag3=3462, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t316006000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t316006000_x9(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t316006000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t316006000_x36() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t316006000_x24():
    """State 0,1"""
    assert t316006000_x25()
    """State 2"""
    return 0

def t316006000_x25():
    """State 0,1"""
    assert t316006000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t316006000_x26():
    """State 0,1"""
    call = t316006000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t316006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t316006000_x27():
    """State 0,1"""
    call = t316006000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t316006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t316006000_x28():
    """State 0,1"""
    call = t316006000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t316006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t316006000_x29():
    """State 0,1"""
    call = t316006000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t316006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t316006000_x30(text4=31602100, flag10=1044369236, mode6=1):
    """State 0,5"""
    assert t316006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:31602100:"Your appetite for learning is impressive."
    # talk:31602101:"You make me proud. To have grown little legs so readily."
    # talk:31602102:"You must have a fabulous teacher."
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag10, FlagState.On)
    """State 6"""
    return 0

def t316006000_x31(text3=_, mode5=1):
    """State 0,4"""
    assert t316006000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t316006000_x32(text2=31680000, flag9=1044362701, mode4=1):
    """State 0,5"""
    assert t316006000_x34() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 1"""
    # talk:31680000:"What's the meaning of this?"
    TalkToPlayer(text2, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t316006000_x33(text1=_, mode3=1):
    """State 0,4"""
    assert t316006000_x34() and CheckSpecificPersonTalkHasEnded(0)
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

def t316006000_x34():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t316006000_x35():
    """State 0,1"""
    assert t316006000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t316006000_x36():
    """State 0,1"""
    assert t316006000_x1()
    """State 2"""
    return 0

def t316006000_x37():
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

def t316006000_x38():
    """State 0,1"""
    if GetEventFlag(3465):
        """State 3"""
        SetEventFlag(1044369202, FlagState.On)
        assert t316006000_x41()
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t316006000_x39():
    """State 0,3"""
    if not GetEventFlag(1044362701):
        """State 1,4"""
        # talk:31680000:"What's the meaning of this?"
        assert t316006000_x32(text2=31680000, flag9=1044362701, mode4=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t316006000_x40():
    """State 0,2"""
    if not GetEventFlag(1044369234):
        """State 3,5"""
        SetEventFlag(1044369234, FlagState.On)
        """State 6"""
        if GetEventFlag(1044369209):
            """State 7"""
            # talk:31680100:"How unfortunate."
            # talk:31680101:"That we should part ways in this manner..."
            assert t316006000_x33(text1=31680100, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
        else:
            """State 8"""
            # talk:31680110:"How unfortunate."
            assert t316006000_x33(text1=31680110, mode3=1)
    else:
        """State 4"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 9"""
    return 0

def t316006000_x41():
    """State 0,1"""
    if not GetEventFlag(1044369209):
        """State 2"""
        def WhilePaused():
            RequestAnimation(90315, -1)
        assert t316006000_x42()
    elif not GetEventFlag(1044369229) and not GetEventFlag(1044369225):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90315, -1)
        assert t316006000_x43()
    else:
        """State 4"""
        def WhilePaused():
            RequestAnimation(90315, -1)
        assert t316006000_x59()
    """State 5"""
    return 0

def t316006000_x42():
    """State 0,16"""
    if not GetEventFlag(1044369208):
        """State 1"""
        if not GetEventFlag(1044369207):
            """State 26"""
            # talk:31600100:"Tarnished, are we? A wonder you should turn up here."
            # talk:31600101:"I am Sellen, a sorcerer, quite plainly."
            # talk:31600102:"Why are you here?"
            assert t316006000_x31(text3=31600100, mode5=1)
            """State 2"""
            SetEventFlag(1044369206, FlagState.On)
        else:
            """State 27"""
            # talk:31600500:"What is it now? Why are you here again?"
            assert t316006000_x31(text3=31600500, mode5=1)
    else:
        """State 33"""
        # talk:31600900:"Well? Have you made up your mind?"
        assert t316006000_x31(text3=31600900, mode5=1)
    """State 17,20"""
    if GetEventFlag(1044369208):
        """State 9"""
        Label('L0')
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 10"""
        # action:23161002:"I still want to learn"
        AddTalkListDataIf(not GetEventFlag(1044369208), 1, 23161002, -1)
        # action:23161010:"I still want to learn sorcery"
        AddTalkListDataIf(GetEventFlag(1044369208), 1, 23161010, -1)
        # action:23161003:"Let me reconsider"
        AddTalkListDataIf(not GetEventFlag(1044369208), 2, 23161003, -1)
        # action:23161011:"I need a bit more time to think"
        AddTalkListDataIf(GetEventFlag(1044369208), 2, 23161011, -1)
        """State 11"""
        OpenConversationChoicesMenu(0)
        """State 14"""
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 12"""
        if GetTalkListEntryResult() == 1:
            """State 32"""
            # talk:31600300:"Well, you are a piece of work."
            # talk:31600301:"Very well. You are now my protégé in glintstone sorcery."
            # talk:31600302:"But I refuse to coddle. Or cast kind words. Never."
            # talk:31600303:"Anticipate grievances, young apprentice."
            assert t316006000_x31(text3=31600300, mode5=1)
            """State 13"""
            SetEventFlag(1044369209, FlagState.On)
            """State 24"""
            if not GetEventFlag(60817):
                """State 23"""
                # gesture:30:Nod In Thought
                AcquireGesture(30)
                SetEventFlag(60817, FlagState.On)
            else:
                """State 25"""
                pass
            """State 35"""
            assert t316006000_x47()
        elif GetTalkListEntryResult() == 2:
            """State 30"""
            # talk:31600800:"Yes, I think that would be wise."
            # talk:31600801:"We must choose our masters wisely."
            assert t316006000_x31(text3=31600800, mode5=1)
            """State 21"""
            SetEventFlag(1044369208, FlagState.On)
        else:
            """State 22"""
            pass
    else:
        """State 3"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 4"""
        # action:23161000:"I want to learn sorcery"
        AddTalkListData(1, 23161000, -1)
        # action:23161001:"Never mind"
        AddTalkListData(2, 23161001, -1)
        """State 5"""
        OpenConversationChoicesMenu(0)
        """State 7"""
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 6"""
        if GetTalkListEntryResult() == 1:
            """State 15"""
            if ComparePlayerStat(PlayerStat.Intelligence, CompareType.GreaterOrEqual, 15):
                """State 31"""
                # talk:31600200:"Ahh, a yen for glintstone sorceries?"
                # talk:31600201:"Well, your aptitude does appear...passable."
                # talk:31600202:"But one must choose one's masters wisely."
                # talk:31600203:"I was exiled from the Academy of Raya Lucaria,"
                # talk:31600204:"as a reviled, apostate witch."
                # talk:31600205:"Do you still wish to learn from me?"
                assert t316006000_x31(text3=31600200, mode5=1)
                Goto('L0')
            else:
                """State 28"""
                # talk:31600700:"Ahh, a yen for glintstone sorceries?"
                # talk:31600701:"I dare say your proclivities are far from ideal..."
                # talk:31600702:"Oh well, perhaps nurture will defy nature, with a bit of luck."
                # talk:31600703:"But one must choose one's masters wisely."
                # talk:31600704:"I was exiled from the Academy of Raya Lucaria,"
                # talk:31600705:"as a reviled, apostate witch."
                # talk:31600706:"Do you still wish to learn from me?"
                assert t316006000_x31(text3=31600700, mode5=1)
                Goto('L0')
        elif GetTalkListEntryResult() == 2:
            """State 18"""
            if not GetEventFlag(1044369207):
                """State 29"""
                # talk:31600400:"Really."
                # talk:31600401:"It's not every day I meet a Tarnished just milling about."
                assert t316006000_x31(text3=31600400, mode5=1)
                """State 19"""
                SetEventFlag(1044369207, FlagState.On)
            else:
                """State 34"""
                # talk:31600600:"..."
                # talk:31600601:"You are quite the enigma, aren't you..."
                assert t316006000_x31(text3=31600600, mode5=1)
        else:
            """State 8"""
            pass
    """State 36"""
    return 0

def t316006000_x43():
    """State 0,1"""
    if not GetEventFlag(1044369210):
        """State 6"""
        # talk:31601000:"Young apprentice. First things first."
        # talk:31601001:"You are a tadpole when it comes to magic. Infantile. Without the legs to walk."
        # talk:31601002:"So, to become a sorcerer, first, you must face your ignorance."
        # talk:31601003:"Now, shall we start learning?"
        assert t316006000_x31(text3=31601000, mode5=1)
        """State 2"""
        SetEventFlag(1044369210, FlagState.On)
        """State 3"""
        Label('L0')
        SetEventFlag(1044362705, FlagState.On)
    else:
        """State 4"""
        if not GetEventFlag(1044362705):
            """State 7"""
            # talk:31601100:"There you are, my apprentice."
            # talk:31601101:"Shall we commence the lesson?"
            assert t316006000_x31(text3=31601100, mode5=1)
            Goto('L0')
        else:
            """State 8"""
            # talk:31601200:"You wish to continue the lesson?"
            # talk:31601201:"Very well, I have time aplenty."
            assert t316006000_x31(text3=31601200, mode5=1)
    """State 5"""
    assert t316006000_x47()
    """State 9"""
    return 0

def t316006000_x44():
    """State 0,2"""
    # talk:31605000:"What's this sorcery, my apprentice?"
    # talk:31605001:"Ah, then you have seen Master Azur."
    # talk:31605002:"Master Azur was a founding glintstone sorcerer, and my first teacher."
    # talk:31605003:"A stern judge of men, but he must have seen something in you."
    # talk:31605004:"You make us both proud."
    # talk:31605005:"We can speak more later, my apprentice."
    assert t316006000_x31(text3=31605000, mode5=1)
    """State 1"""
    SetEventFlag(1044369224, FlagState.On)
    """State 3"""
    return 0

def t316006000_x45():
    """State 0,3"""
    # talk:31608000:"Who could've guessed. What a place to find Master Lusat..."
    # talk:31608001:"You have my gratitude. This is all your work."
    # talk:31608002:"I am truly pleased to have you as an apprentice, and a kindred spirit."
    # talk:31608003:"This is a mere token of my thanks. Please, take it."
    assert t316006000_x31(text3=31608000, mode5=1)
    """State 2"""
    RequestAnimation(90200, -1)
    assert GetCurrentStateElapsedTime() > 1
    """State 1"""
    SetEventFlag(1044369228, FlagState.On)
    """State 5"""
    # lot:101030:Starlight Shards
    assert t316006000_x3(lot1=101030)
    """State 4"""
    # talk:31608100:"This brings us a full step closer."
    # talk:31608101:"The bodies of Masters Azur and Lusat can be admitted to the academy."
    # talk:31608102:"If only I could undo these wretched shackles..."
    assert t316006000_x31(text3=31608100, mode5=1)
    """State 6"""
    return 0

def t316006000_x46():
    """State 0,2"""
    if not GetEventFlag(9130):
        """State 3"""
        # talk:31603100:"Well, well..."
        # talk:31603101:"Seluvis is not a name I ever wanted to hear again..."
        # talk:31603102:"But, fine. If it will help you, my apprentice, I offer my knowledge."
        # talk:31603103:"The stars alter the fate of the Carian royal family. And the fate of your mistress, Ranni."
        # talk:31603104:"But long ago, General Radahn challenged the swirling constellations, and in a crushing victory, arrested their cycles."
        # talk:31603105:"Now, he is the force that repulses the stars."
        # talk:31603106:"If General Radahn were to die, the stars would resume their movement."
        # talk:31603107:"And so, too, would Ranni's destiny."
        assert t316006000_x31(text3=31603100, mode5=1)
    else:
        """State 4"""
        # talk:31603110:"Well, well..."
        # talk:31603111:"Seluvis is not a name I ever wanted to hear again..."
        # talk:31603112:"But, fine. If it will help you, my apprentice, I offer my knowledge."
        # talk:31603113:"The stars alter the fate of the Carian royal family. And the fate of your mistress, Ranni."
        # talk:31603114:"But long ago, General Radahn challenged the swirling constellations, and in a crushing victory, arrested their cycles."
        # talk:31603115:"Now, he is the force that repulses the stars."
        assert t316006000_x31(text3=31603110, mode5=1)
    """State 1"""
    SetEventFlag(1044369223, FlagState.On)
    """State 5"""
    return 0

def t316006000_x47():
    """State 0"""
    while True:
        """State 1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 14"""
        assert t316006000_x50()
        """State 20"""
        assert t316006000_x61()
        """State 8"""
        if GetEventFlag(3465):
            """State 13"""
            assert t316006000_x48()
            """State 19"""
            assert t316006000_x62()
        else:
            """State 10"""
            pass
        """State 2"""
        # action:23160003:"Study sorcery"
        AddTalkListData(1, 23160003, -1)
        # action:23160007:"About the request"
        AddTalkListDataIf(GetEventFlag(1044369212), 50, 23160007, -1)
        # action:23160009:"Show letter of introduction"
        AddTalkListDataIf(GetEventFlag(1044369214), 50, 23160009, -1)
        # action:23160010:"Show Azur's sorcery"
        AddTalkListDataIf(GetEventFlag(1044369215), 50, 23160010, -1)
        # action:23160011:"Tell me your story"
        AddTalkListDataIf(GetEventFlag(1044369216), 50, 23160011, -1)
        # action:23160012:"I'll help restore the primeval current"
        AddTalkListDataIf(GetEventFlag(1044369217), 50, 23160012, -1)
        # action:23160013:"I have a favor to ask"
        AddTalkListDataIf(GetEventFlag(1044369218), 50, 23160013, -1)
        # action:23160014:"Lusat's location"
        AddTalkListDataIf(GetEventFlag(1044369219), 50, 23160014, -1)
        # action:23160015:"About glintstone sorcery"
        AddTalkListDataIf(GetEventFlag(1044369220), 50, 23160015, -1)
        # action:23160016:"Talk"
        AddTalkListDataIf(GetEventFlag(14009256), 50, 23160016, -1)
        # action:23160017:"Talk"
        AddTalkListDataIf(GetEventFlag(14009257), 50, 23160017, -1)
        # action:23160018:"About Lusat"
        AddTalkListDataIf(GetEventFlag(14009258), 50, 23160018, -1)
        # action:23160019:"Lusat's location"
        AddTalkListDataIf(GetEventFlag(14009259), 50, 23160019, -1)
        # action:23160008:"About the request"
        AddTalkListDataIf(GetEventFlag(1044369213), 60, 23160008, -1)
        # action:23160027:"Lead on Lusat"
        AddTalkListDataIf(GetEventFlag(1044369249), 61, 23160027, -1)
        # action:23160020:"Give a scroll"
        AddTalkListDataIf(GetEventFlag(1044369238), 70, 23160020, -1)
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 3"""
        ShowShopMessage(TalkOptionsType.Regular)
        """State 4"""
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6"""
            OpenRegularShop(100050, 100074)
            RecordPlayLog(5)
            """State 7"""
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            continue
        elif GetTalkListEntryResult() == 50:
            """State 15"""
            assert t316006000_x49()
        elif GetTalkListEntryResult() == 60:
            """State 16"""
            assert t316006000_x53()
        elif GetTalkListEntryResult() == 61:
            """State 18"""
            assert t316006000_x60()
        elif GetTalkListEntryResult() == 70:
            """State 11"""
            SetEventFlag(1044362707, FlagState.Off)
            """State 21"""
            assert t316006000_x63()
            """State 12"""
            assert CheckSpecificPersonTalkHasEnded(0)
            continue
        else:
            """State 17"""
            assert t316006000_x58()
            """State 22"""
            return 0
        """State 9"""
        assert CheckSpecificPersonTalkHasEnded(0)

def t316006000_x48():
    """State 0,8"""
    if GetEventFlag(1044369221) and not GetEventFlag(1044369222):
        """State 1"""
        SetEventFlag(1044369212, FlagState.On)
    # goods:8143:Seluvis's Introduction
    elif (not GetEventFlag(1044369223) and ComparePlayerInventoryNumber(ItemType.Goods, 8143, CompareType.GreaterOrEqual,
          1, False)):
        """State 2"""
        SetEventFlag(1044369214, FlagState.On)
    # eventflag:400440:lot:104400:Comet Azur
    elif GetEventFlag(400440) and not GetEventFlag(1044369224):
        """State 3"""
        SetEventFlag(1044369215, FlagState.On)
    elif GetEventFlag(1044369224) and not GetEventFlag(1044369225) and not GetEventFlag(1044369226):
        """State 4"""
        SetEventFlag(1044369216, FlagState.On)
    elif not GetEventFlag(1044369225) and GetEventFlag(1044369226) and not GetEventFlag(1044369229):
        """State 5"""
        SetEventFlag(1044369217, FlagState.On)
    elif (GetEventFlag(1044369225) and not GetEventFlag(1044369227)) or (GetEventFlag(1044369229) and not GetEventFlag(1044369227)):
        """State 6"""
        SetEventFlag(1044369218, FlagState.On)
    # eventflag:400430:lot:104300:Stars of Ruin
    elif GetEventFlag(1044369227) and GetEventFlag(400430) and not GetEventFlag(1044369228):
        """State 7"""
        SetEventFlag(1044369219, FlagState.On)
    elif not GetEventFlag(1044369230) and GetEventFlag(1044369237):
        """State 9"""
        SetEventFlag(1044369220, FlagState.On)
    else:
        """State 10"""
        pass
    """State 11"""
    if GetEventFlag(1044369222) and not GetEventFlag(1044369231):
        """State 12"""
        SetEventFlag(1044369213, FlagState.On)
    else:
        """State 13"""
        pass
    """State 14"""
    # eventflag:400430:lot:104300:Stars of Ruin
    if GetEventFlag(1044369227) and not GetEventFlag(400430):
        """State 15"""
        SetEventFlag(1044369249, FlagState.On)
    else:
        """State 16"""
        pass
    """State 17"""
    return 0

def t316006000_x49():
    """State 0,1"""
    if GetEventFlag(1044369211):
        """State 3"""
        assert t316006000_x51()
    elif GetEventFlag(1044369212):
        """State 4"""
        assert t316006000_x52()
    elif GetEventFlag(1044369214):
        """State 5"""
        assert t316006000_x46()
    elif GetEventFlag(1044369215):
        """State 6"""
        assert t316006000_x44()
    elif GetEventFlag(1044369216):
        """State 7"""
        assert t316006000_x54()
    elif GetEventFlag(1044369218):
        """State 10"""
        assert t316006000_x55()
    elif GetEventFlag(1044369219):
        """State 11"""
        assert t316006000_x45()
    elif GetEventFlag(1044369217):
        """State 8"""
        assert t316006000_x56()
    elif GetEventFlag(1044369220):
        """State 9"""
        assert t316006000_x57()
    else:
        """State 2"""
        pass
    """State 12"""
    return 0

def t316006000_x50():
    """State 0,1"""
    SetEventFlag(1044369211, FlagState.Off)
    SetEventFlag(1044369212, FlagState.Off)
    SetEventFlag(1044369213, FlagState.Off)
    SetEventFlag(1044369214, FlagState.Off)
    SetEventFlag(1044369215, FlagState.Off)
    SetEventFlag(1044369216, FlagState.Off)
    SetEventFlag(1044369218, FlagState.Off)
    SetEventFlag(1044369219, FlagState.Off)
    SetEventFlag(1044369217, FlagState.Off)
    SetEventFlag(1044369220, FlagState.Off)
    SetEventFlag(1044369249, FlagState.Off)
    """State 2"""
    return 0

def t316006000_x51():
    """State 0,2"""
    # talk:31609000:"My apprentice. Give me a moment later."
    # talk:31609001:"I have a favour to ask."
    assert t316006000_x31(text3=31609000, mode5=1)
    """State 1"""
    SetEventFlag(1044369221, FlagState.On)
    """State 3"""
    return 0

def t316006000_x52():
    """State 0,1"""
    SetEventFlag(1044369222, FlagState.On)
    """State 2"""
    # talk:31609010:"The form you see before you is merely a projection."
    # talk:31609011:"My body lies elsewhere. But the academy's shackles prevent it being moved."
    # talk:31609012:"My body is on the Weeping Peninsula, at the southern tip of the Lands Between,"
    # talk:31609013:"imprisoned in the ruins just down from the Church of Marika, past the plain of the Wandering Mausoleum."
    # talk:31609014:"Can you make the journey to my body?"
    # talk:31609015:"I have something that I can only trust with you."
    assert t316006000_x31(text3=31609010, mode5=1)
    """State 3"""
    return 0

def t316006000_x53():
    """State 0,1"""
    # talk:31609200:"My body is on the Weeping Peninsula, at the southern tip of the Lands Between,"
    # talk:31609201:"imprisoned in the ruins just down from the Church of Marika, past the plain of the Wandering Mausoleum."
    # talk:31609202:"Can you make the journey to my body?"
    # talk:31609203:"I have something that I can only trust with you."
    assert t316006000_x31(text3=31609200, mode5=1)
    """State 2"""
    return 0

def t316006000_x54():
    """State 0,11"""
    # talk:31606000:"If you recall, I was exiled from the Academy of Raya Lucaria."
    # talk:31606001:"It was for attempting to restore the primeval current of glintstone sorcery."
    # talk:31606002:"The toothless pedantry peddled by the Carian royal family can rot for all I care."
    # talk:31606003:"I want glintstone sorceries that open our minds, unbound by terrestrial taboos."
    # talk:31606004:"No matter what we give in return."
    # talk:31606005:"My apprentice. I presume nothing."
    # talk:31606006:"Teacher and student are not bound to tread the same path."
    # talk:31606007:"But hear me out, my apprentice."
    # talk:31606008:"I need your help to restore the primeval current of glintstone sorcery."
    # talk:31606009:"Perhaps this is a journey we could take together?"
    assert t316006000_x31(text3=31606000, mode5=1)
    """State 2"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 3"""
    # action:23161006:"Let us journey together"
    AddTalkListData(1, 23161006, -1)
    # action:23161007:"Let me think about it"
    AddTalkListData(2, 23161007, -1)
    """State 4"""
    OpenConversationChoicesMenu(0)
    """State 5"""
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 6"""
    if GetTalkListEntryResult() == 1:
        """State 9"""
        # talk:31606100:"Splendid. I thank you."
        # talk:31606101:"This pleases me. It's been far too long since I found a fellow kindred spirit."
        # talk:31606102:"You must have a fabulous teacher."
        assert t316006000_x31(text3=31606100, mode5=1)
        """State 1"""
        SetEventFlag(1044369225, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 10"""
        # talk:31606200:"Forgive me, it was an outlandish idea to begin with."
        # talk:31606201:"And I fear quite presumptuous of me, as well."
        # talk:31606202:"Don't give it another thought, my apprentice."
        assert t316006000_x31(text3=31606200, mode5=1)
        """State 7"""
        SetEventFlag(1044369226, FlagState.On)
    else:
        """State 8"""
        pass
    """State 12"""
    return 0

def t316006000_x55():
    """State 0,2"""
    # talk:31607000:"I need your help, my apprentice."
    # talk:31607001:"Master Lusat is another founding glintstone sorcerer."
    # talk:31607002:"And like Master Azur, he was banished from the academy. Now he languishes, imprisoned somewhere."
    # talk:31607003:"My apprentice, can you find Master Lusat?"
    # talk:31607004:"With this glintstone key, you should be able to cross the boundary that encloses him."
    assert t316006000_x31(text3=31607000, mode5=1)
    """State 1"""
    SetEventFlag(1044369227, FlagState.On)
    """State 4"""
    # lot:101020:Sellian Sealbreaker
    assert t316006000_x3(lot1=101020)
    """State 3"""
    # talk:31607100:"I need him to restore the primeval current of glintstone sorcery."
    # talk:31607101:"He's nigh a child of the stars, such is his body now..."
    assert t316006000_x31(text3=31607100, mode5=1)
    """State 5"""
    return 0

def t316006000_x56():
    """State 0,2"""
    # talk:31606300:"Really? My apprentice."
    # talk:31606301:"You must have given this quite some thought."
    # talk:31606302:"Splendid. I thank you. This pleases me."
    # talk:31606303:"It's been far too long since I found a fellow kindred spirit."
    assert t316006000_x31(text3=31606300, mode5=1)
    """State 1"""
    SetEventFlag(1044369229, FlagState.On)
    """State 3"""
    return 0

def t316006000_x57():
    """State 0,2"""
    # talk:31602000:"Our art draws upon the powers embedded in glintstone."
    # talk:31602001:"But what is the nature of such power?"
    # talk:31602002:"Glintstone is the amber of the cosmos."
    # talk:31602003:"Golden amber contains the remnants of ancient life, and houses its vitality,"
    # talk:31602004:"while glintstone contains residual life, and thus the vitality of the stars."
    # talk:31602005:"It should not be forgotten,"
    # talk:31602006:"that glintstone sorcery is the study of the stars, and the life therein."
    # talk:31602007:"A fact lost on most sorcerers, these days..."
    assert t316006000_x31(text3=31602000, mode5=1)
    """State 1"""
    SetEventFlag(1044369230, FlagState.On)
    """State 3"""
    return 0

def t316006000_x58():
    """State 0,1"""
    if GetEventFlag(1044369235) and not GetEventFlag(1044369236):
        """State 2"""
        # talk:31602100:"Your appetite for learning is impressive."
        # talk:31602101:"You make me proud. To have grown little legs so readily."
        # talk:31602102:"You must have a fabulous teacher."
        assert t316006000_x30(text4=31602100, flag10=1044369236, mode6=1)
    else:
        pass
    """State 3"""
    return 0

def t316006000_x59():
    """State 0,3"""
    if GetEventFlag(1044369227) and GetEventFlag(9130) and not GetEventFlag(1044362705) and not GetEventFlag(1044369222):
        """State 8"""
        # talk:31609000:"My apprentice. Give me a moment later."
        # talk:31609001:"I have a favour to ask."
        assert t316006000_x31(text3=31609000, mode5=1)
        """State 4"""
        SetEventFlag(1044369221, FlagState.On)
        """State 2"""
        Label('L0')
        SetEventFlag(1044362705, FlagState.On)
    else:
        """State 1"""
        if not GetEventFlag(1044362705):
            """State 6"""
            # talk:31606400:"There you are, my apprentice."
            # talk:31606401:"Shall we commence the lesson?"
            assert t316006000_x31(text3=31606400, mode5=1)
            Goto('L0')
        else:
            """State 7"""
            # talk:31606500:"You wish to resume the lesson?"
            # talk:31606501:"Indeed, that would be the wiser option."
            assert t316006000_x31(text3=31606500, mode5=1)
    """State 5"""
    assert t316006000_x47()
    """State 9"""
    return 0

def t316006000_x60():
    """State 0,1"""
    # talk:31607200:"After his expulsion from the academy, I heard that Master Lusat returned to his home."
    # talk:31607201:"A place called Sellia, in the eastern Caelid Wilds."
    # talk:31607202:"Thinking about it, I obtained the glintstone key I gave you from a Sellian sorcerer."
    # talk:31607203:"It wouldn't be too much of a leap to suppose he's still cooped up nearby..."
    assert t316006000_x31(text3=31607200, mode5=1)
    """State 2"""
    return 0

def t316006000_x61():
    """State 0,1"""
    SetEventFlag(1044369238, FlagState.Off)
    SetEventFlag(1044369239, FlagState.Off)
    SetEventFlag(1044369240, FlagState.Off)
    SetEventFlag(1044369243, FlagState.Off)
    """State 2"""
    return 0

def t316006000_x62():
    """State 0"""
    while True:
        """State 1"""
        # goods:8850:Conspectus Scroll
        if (ComparePlayerInventoryNumber(ItemType.Goods, 8850, CompareType.GreaterOrEqual, 1, False) and not GetEventFlag(1044369239)
            and not GetEventFlag(1044369244)):
            """State 2"""
            SetEventFlag(1044369239, FlagState.On)
        # goods:8866:Academy Scroll
        elif (ComparePlayerInventoryNumber(ItemType.Goods, 8866, CompareType.GreaterOrEqual, 1, False) and not
              GetEventFlag(1044369243) and not GetEventFlag(1044369250)):
            """State 6"""
            SetEventFlag(1044369243, FlagState.On)
        # goods:8851:Royal House Scroll
        elif (ComparePlayerInventoryNumber(ItemType.Goods, 8851, CompareType.GreaterOrEqual, 1, False) and not
              GetEventFlag(1044369240) and not GetEventFlag(1044369245)):
            """State 3"""
            SetEventFlag(1044369240, FlagState.On)
        else:
            """State 5,7"""
            return 0
        """State 4"""
        SetEventFlag(1044369238, FlagState.On)

def t316006000_x63():
    """State 0"""
    while True:
        """State 1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 16"""
        assert t316006000_x50()
        """State 15"""
        assert t316006000_x61()
        """State 17"""
        assert t316006000_x62()
        """State 8"""
        if GetEventFlag(1044369238):
            """State 2"""
            # action:23160021:"Give the Conspectus Scroll"
            AddTalkListDataIf(GetEventFlag(1044369239), 1, 23160021, -1)
            # action:23160028:"Give the Academy Scroll"
            AddTalkListDataIf(GetEventFlag(1044369243), 2, 23160028, -1)
            # action:23160022:"Give the Royal House Scroll"
            AddTalkListDataIf(GetEventFlag(1044369240), 3, 23160022, -1)
            # action:23160026:"Don't give a scroll"
            AddTalkListData(99, 23160026, -1)
            """State 3"""
            ShowShopMessage(TalkOptionsType.Regular)
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 6"""
            if GetTalkListEntryResult() == 1:
                """State 10"""
                # goods:8850:Conspectus Scroll
                PlayerEquipmentQuantityChange(ItemType.Goods, 8850, -1)
                """State 11"""
                SetEventFlag(1044369244, FlagState.On)
            elif GetTalkListEntryResult() == 2:
                """State 13"""
                # goods:8866:Academy Scroll
                PlayerEquipmentQuantityChange(ItemType.Goods, 8866, -1)
                """State 12"""
                SetEventFlag(1044369250, FlagState.On)
            elif GetTalkListEntryResult() == 3:
                """State 4"""
                # goods:8851:Royal House Scroll
                PlayerEquipmentQuantityChange(ItemType.Goods, 8851, -1)
                """State 5"""
                SetEventFlag(1044369245, FlagState.On)
            else:
                """State 7"""
                Goto('L0')
            """State 9,14"""
            # talk:31615000:"Oh, is that a scroll? Takes me back to my academy days."
            # talk:31615001:"Very well. This is sorcery with which I'm not entirely unfamiliar."
            # talk:31615002:"I'll be sure to incorporate it into one of your lessons."
            # talk:31615003:"Never lose that inquisitive spirit, my apprentice."
            assert t316006000_x31(text3=31615000, mode5=1) and CheckSpecificPersonTalkHasEnded(0)
            continue
        else:
            pass
        """State 18"""
        Label('L0')
        return 0

