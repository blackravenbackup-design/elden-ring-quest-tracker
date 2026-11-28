# -*- coding: utf-8 -*-
def t416002101_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t416002101_x6(flag1=4403, flag2=4401, flag3=4402, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t416002101_1000():
    """State 0,2,3"""
    def WhilePaused():
        RequestAnimation(90305, -1)
    assert t416002101_x41()
    """State 1"""
    EndMachine(1000)
    Quit()

def t416002101_1001():
    """State 0,2,3"""
    assert t416002101_x36()
    """State 1"""
    EndMachine(1001)
    Quit()

def t416002101_1101():
    """State 0,2,3"""
    assert t416002101_x37()
    """State 1"""
    EndMachine(1101)
    Quit()

def t416002101_1102():
    """State 0,2,3"""
    t416002101_x38()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t416002101_1103():
    """State 0,2,3"""
    assert t416002101_x39()
    """State 1"""
    EndMachine(1103)
    Quit()

def t416002101_2000():
    """State 0,2,3"""
    assert t416002101_x40()
    """State 1"""
    EndMachine(2000)
    Quit()

def t416002101_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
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

def t416002101_x1():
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

def t416002101_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t416002101_x3(lot1=106200):
    """State 0,1"""
    # lot:106200:Letter for Freyja
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t416002101_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t416002101_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t416002101_x1()
    else:
        """State 4,7"""
        call = t416002101_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t416002101_x1()
    """State 9"""
    return 0

def t416002101_x5():
    """State 0,1"""
    assert t416002101_x1()
    """State 2"""
    return 0

def t416002101_x6(flag1=4403, flag2=4401, flag3=4402, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t416002101_x23(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t416002101_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t416002101_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t416002101_x10(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t416002101_x14(val1=val1, z1=z1)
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
            call = t416002101_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t416002101_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t416002101_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t416002101_x8(val2=10, val3=12):
    """State 0,1"""
    call = t416002101_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t416002101_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t416002101_x9(flag1=4403, val2=10, val3=12):
    """State 0,8"""
    assert t416002101_x35()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t416002101_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t416002101_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t416002101_x10(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t416002101_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t416002101_x0(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t416002101_x11(machine1=_, val6=_):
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

def t416002101_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t416002101_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t416002101_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t416002101_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t416002101_x13():
    """State 0,1"""
    assert t416002101_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t416002101_x14(val1=5, z1=1):
    """State 0,2"""
    assert t416002101_x24()
    """State 1"""
    call = t416002101_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t416002101_x26()
    """State 4"""
    return 0

def t416002101_x15():
    """State 0,1"""
    assert t416002101_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t416002101_x16(val5=12):
    """State 0,1"""
    call = t416002101_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t416002101_x27()
    """State 3"""
    return 0

def t416002101_x17():
    """State 0,1"""
    assert t416002101_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t416002101_x18(val2=10, val3=12):
    """State 0,5"""
    assert t416002101_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t416002101_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t416002101_x29()
    """Unused"""
    """State 6"""
    return 0

def t416002101_x19():
    """State 0,2"""
    call = t416002101_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t416002101_x20():
    """State 0,1"""
    assert t416002101_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t416002101_x21():
    """State 0,1"""
    assert t416002101_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t416002101_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t416002101_x23(flag1=4403, flag2=4401, flag3=4402, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t416002101_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t416002101_x9(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t416002101_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t416002101_x34() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t416002101_x24():
    """State 0,1"""
    assert t416002101_x25()
    """State 2"""
    return 0

def t416002101_x25():
    """State 0,1"""
    assert t416002101_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t416002101_x26():
    """State 0,1"""
    call = t416002101_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t416002101_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t416002101_x27():
    """State 0,1"""
    call = t416002101_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t416002101_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t416002101_x28():
    """State 0,1"""
    call = t416002101_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t416002101_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t416002101_x29():
    """State 0,1"""
    call = t416002101_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t416002101_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t416002101_x30(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t416002101_x2() and CheckSpecificPersonTalkHasEnded(0)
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
    SetEventFlag(flag9, FlagState.On)
    """State 6"""
    return 0

def t416002101_x31(text1=_, mode3=1):
    """State 0,4"""
    assert t416002101_x32() and CheckSpecificPersonTalkHasEnded(0)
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

def t416002101_x32():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t416002101_x33():
    """State 0,1"""
    assert t416002101_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t416002101_x34():
    """State 0,1"""
    assert t416002101_x1()
    """State 2"""
    return 0

def t416002101_x35():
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

def t416002101_x36():
    """State 0,1"""
    # talk:116240000:"Righteous Tarnished."
    # talk:116240001:"You should have taken stock of your limitations."
    assert t416002101_x31(text1=116240000, mode3=1)
    """State 2"""
    return 0

def t416002101_x37():
    """State 0,6"""
    SetEventFlag(21012728, FlagState.On)
    GiveSpEffectToSelf(9920)
    """State 4"""
    if not GetEventFlag(4401) and not GetEventFlag(21012727):
        """State 2,1"""
        SetEventFlag(21012722, FlagState.On)
        """State 7"""
        # talk:116210000:"Ungh..."
        # talk:116210001:"What on earth is the matter?"
        assert t416002101_x31(text1=116210000, mode3=1)
    else:
        """State 3"""
        pass
    """State 5"""
    SetEventFlag(21012727, FlagState.On)
    """State 8"""
    return 0

def t416002101_x38():
    """State 0,2"""
    if not GetEventFlag(21019302):
        """State 3,7"""
        SetEventFlag(21019302, FlagState.On)
        """State 6"""
        SetEventFlag(21012724, FlagState.On)
        """State 9"""
        # talk:116230000:"There is no denying it, now."
        # talk:116230001:"A culling appears to be on the cards."
        # talk:116230002:"One that won't overlook even an aging soldier as myself..."
        assert t416002101_x31(text1=116230000, mode3=1)
    elif not GetEventFlag(21012724):
        """State 4,8"""
        SetEventFlag(21012724, FlagState.On)
    else:
        """State 5"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 10"""
    return 0

def t416002101_x39():
    """State 0,1"""
    SetEventFlag(21019329, FlagState.On)
    """State 2"""
    # talk:116250000:"I only wanted to play my part..."
    # talk:116250001:"Curse these ageing bones..."
    assert t416002101_x31(text1=116250000, mode3=1)
    """State 3"""
    return 0

def t416002101_x40():
    """State 0,6"""
    # actionbutton:6000:"Talk"
    call = t416002101_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000)
    if call.Done():
        pass
    elif GetDistanceToPlayer() > 5 and not GetEventFlag(21012728) and DoesSelfHaveSpEffect(9615):
        """State 1,3"""
        Label('L0')
        """State 7"""
        assert t416002101_x46()
    elif GetDistanceToPlayer() > 12 and GetEventFlag(21012728) and DoesSelfHaveSpEffect(9615):
        """State 2,4"""
        SetEventFlag(21012728, FlagState.Off)
        Goto('L0')
    """State 8"""
    return 0
    """Unused"""
    """State 5"""
    SetEventFlag(21012729, FlagState.Off)
    Quit()

def t416002101_x41():
    """State 0,1,13"""
    GiveSpEffectToSelf(9921)
    if not GetEventFlag(21012727):
        """State 14,2"""
        if not GetEventFlag(21019310):
            """State 3,18"""
            assert t416002101_x42()
        else:
            """State 4,5"""
            if not GetEventFlag(21019320):
                """State 6,19"""
                # talk:116110000:"Righteous Tarnished. You have my gratitude."
                # talk:116110001:"You have given me the answers I needed."
                # talk:116110002:"But I can hardly fathom it. Such folly, unto the end."
                # talk:116110003:"I am a warrior, but I've aged. I cannot afford to act hastily."
                # talk:116110004:"Curse it all. I know my limits."
                # talk:116110005:"I could spend the rest of my life honing my craft, and still that creature would be out of my blade's reach."
                assert t416002101_x30(text2=116110000, flag9=21019320, mode4=1)
                """State 8"""
                SetEventFlag(21019314, FlagState.On)
                """State 9"""
                if not GetEventFlag(21019316):
                    """State 10,12"""
                    SetEventFlag(21019322, FlagState.On)
                else:
                    """State 11"""
                    pass
            else:
                """State 7,20"""
                assert t416002101_x43()
    else:
        """State 15,21"""
        # talk:116220000:"Have you come to your senses?"
        # talk:116220001:"Now, there's no need for any hand-wringing."
        # talk:116220002:"The way the world is, I'd say it's a wonder people don't lash out more often."
        assert t416002101_x30(text2=116220000, flag9=21019313, mode4=1)
        """State 16"""
        SetEventFlag(21012727, FlagState.Off)
    """State 22"""
    return 0
    """Unused"""
    """State 17"""
    SetEventFlag(21012729, FlagState.On)
    Quit()

def t416002101_x42():
    """State 0,1"""
    if not GetEventFlag(21019305):
        """State 2,7"""
        if GetEventFlag(2045429213) or GetEventFlag(2045429221):
            """State 8,10"""
            # talk:116070000:"Righteous Tarnished. It's been some time."
            # talk:116070001:"After unburdening my soul to you, I had hoped to make a fresh start."
            # talk:116070002:"But there was one thought I could not dislodge from my mind."
            # talk:116070003:"So here I am, quite unable to move on."
            assert t416002101_x30(text2=116070000, flag9=21019305, mode4=1)
        else:
            """State 9,13"""
            # talk:116071000:"Righteous Tarnished. It's been some time."
            # talk:116071001:"...There was one thought I could not dislodge from my mind."
            # talk:116071002:"So here I am, quite unable to move on."
            assert t416002101_x30(text2=116071000, flag9=21019305, mode4=1)
    else:
        """State 3,4"""
        if not GetEventFlag(21019307):
            """State 5,11"""
            # talk:116080000:"After Lord Mohg's slaying at his dynastic palace,"
            # talk:116080001:"it appears his body has been absconded with."
            # talk:116080002:"And taken straight to Kind Miquella."
            # talk:116080003:"Surely you recall that I once served Lord Mohg as a Pureblood Knight."
            # talk:116080004:"After failing him in every regard, and losing sight of my vows,"
            # talk:116080005:"I'd do anything to make amends, in whatever meagre way I can."
            assert t416002101_x30(text2=116080000, flag9=21019307, mode4=1)
        else:
            """State 6,12"""
            assert t416002101_x44()
    """State 14"""
    return 0

def t416002101_x43():
    """State 0,10"""
    if not GetEventFlag(21019316):
        """State 11,22"""
        Label('L0')
        # talk:116111000:"The absolute folly of it all."
        assert t416002101_x30(text2=116111000, flag9=21019312, mode4=1)
        """State 5"""
        if GetEventFlag(21019360) and not GetEventFlag(21019316):
            """State 6,1"""
            ClearTalkListData()
            ClearPreviousMenuSelection()
            """State 2"""
            # action:24160008:"Tell him about Freyja's decision"
            AddTalkListDataIf(GetEventFlag(21019360) and not GetEventFlag(21019316), 1, 24160008, -1)
            # action:24160004:"Leave"
            AddTalkListData(2, 24160004, -1)
            """State 3"""
            OpenConversationChoicesMenu(0)
            """State 4"""
            if GetTalkListEntryResult() == 1:
                """State 8,23"""
                # talk:116125000:"Freyja, by the gods..."
                # talk:116125001:"She must be feeling the need to reaffirm her allegiance before she heads to war..."
                # talk:116125002:"A true Redmane she is, hardly troubled by the rot."
                # talk:116125003:"..."
                # talk:116125004:"Righteous Tarnished."
                # talk:116125005:"Could you please give this to Freyja?"
                # talk:116125006:"Thanks to you, she, too, will have the answer she requires."
                # talk:116125007:"Yes, I can see her barreling into the fray right now..."
                assert t416002101_x30(text2=116125000, flag9=21019322, mode4=1)
                """State 17"""
                SetEventFlag(21019317, FlagState.On)
                """State 16"""
                SetEventFlag(21019316, FlagState.On)
                """State 27"""
                # lot:106200:Letter for Freyja
                assert t416002101_x3(lot1=106200)
            elif GetTalkListEntryResult() == 2 or GetTalkListEntryResult() == 0:
                """State 9"""
                pass
        else:
            """State 7"""
            pass
    else:
        """State 12,19"""
        if not GetEventFlag(21019317) and not GetEventFlag(21019318):
            """State 21"""
            Goto('L0')
        else:
            """State 20,13"""
            if not GetEventFlag(21019317):
                """State 14,24"""
                # talk:116120000:"Righteous Tarnished."
                # talk:116120001:"Could you please give this to Freyja?"
                # talk:116120002:"Thanks to you, she, too, will have the answer she requires."
                # talk:116120003:"Freyja possesses a youth I no longer have."
                # talk:116120004:"This knowledge will surely stoke the flames of valour within her."
                # talk:116120005:"Yes, I can see her barreling into the fray right now..."
                assert t416002101_x30(text2=116120000, flag9=21019323, mode4=1)
                """State 18"""
                SetEventFlag(21019317, FlagState.On)
                """State 25"""
                # lot:106200:Letter for Freyja
                assert t416002101_x3(lot1=106200)
            else:
                """State 15,26"""
                assert t416002101_x45()
    """State 28"""
    return 0

def t416002101_x44():
    """State 0,11"""
    if not GetEventFlag(21019316):
        """State 12,17"""
        # talk:116090000:"What could they possibly have in mind for Lord Mohg's remains?"
        # talk:116090001:"The implications are rather...unnerving."
        assert t416002101_x30(text2=116090000, flag9=21019308, mode4=1)
    else:
        """State 13,18"""
        # talk:116096000:"Hmm, it does make one think..."
        # talk:116096001:"Perhaps our concerns are but two sides of the same coin?"
        assert t416002101_x30(text2=116096000, flag9=21019309, mode4=1)
    """State 5"""
    # goods:2008014:Secret Rite Scroll
    if (ComparePlayerInventoryNumber(ItemType.Goods, 2008014, CompareType.Equal, 1, False) or (GetEventFlag(21019360)
        and not GetEventFlag(21019316))):
        """State 6,1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 2"""
        # goods:2008014:Secret Rite Scroll
        # action:24160003:"Hand over Secret Rite Scroll"
        AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, 2008014, CompareType.Equal, 1, False), 1,
                          24160003, -1)
        # action:24160008:"Tell him about Freyja's decision"
        AddTalkListDataIf(GetEventFlag(21019360) and not GetEventFlag(21019316), 2, 24160008, -1)
        # action:24160004:"Leave"
        AddTalkListData(3, 24160004, -1)
        """State 3"""
        OpenConversationChoicesMenu(0)
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 8,16"""
            # talk:116100000:"Well, what's this..."
            # talk:116100001:"..."
            # talk:116100002:"Yes, yes, I should have known."
            # talk:116100003:"Even the truth was itself mere folly."
            # talk:116100004:"As if using Lord Mohg to gain entrance to the land of shadow were not enough,"
            # talk:116100005:"he plans to use his corpse as the vessel of his king consort."
            # talk:116100006:"He has forsaken Lord Mohg's soul. He desires only his empty shell."
            # talk:116100007:"It beggars belief, but…"
            # talk:116100008:"I'm afraid Tender Miquella fails to grasp the humiliation implied by this act."
            # talk:116100009:"One thing is certain. My dear lord deserved better."
            assert t416002101_x30(text2=116100000, flag9=21019310, mode4=1)
            """State 10"""
            # goods:2008014:Secret Rite Scroll
            PlayerEquipmentQuantityChange(ItemType.Goods, 2008014, -1)
        elif GetTalkListEntryResult() == 2:
            """State 14,19"""
            # talk:116095000:"Freyja, by the gods..."
            # talk:116095001:"She must be feeling the need to reaffirm her allegiance before she heads to war..."
            # talk:116095002:"A true Redmane she is, hardly troubled by the rot."
            # talk:116095003:"But no-one is without their shortcomings..."
            # talk:116095004:"She has a hard road ahead..."
            assert t416002101_x30(text2=116095000, flag9=21019311, mode4=1)
            """State 15"""
            SetEventFlag(21019316, FlagState.On)
        elif GetTalkListEntryResult() == 3 or GetTalkListEntryResult() == 0:
            """State 9"""
            pass
    else:
        """State 7"""
        pass
    """State 20"""
    return 0

def t416002101_x45():
    """State 0,1"""
    if not GetEventFlag(21019321):
        """State 2,16"""
        # talk:116121000:"Perhaps I shouldn't meddle in her affairs..."
        # talk:116121001:"But this is the only way I can help..."
        assert t416002101_x30(text2=116121000, flag9=21019324, mode4=1)
        """State 13"""
        if not GetEventFlag(21019322):
            """State 14,4"""
            if GetEventFlag(21019365):
                """State 5,7"""
                ClearTalkListData()
                ClearPreviousMenuSelection()
                """State 8"""
                # action:24160005:"Pass on Freyja's message"
                AddTalkListDataIf(GetEventFlag(21019365) and not GetEventFlag(21019321), 1, 24160005, -1)
                # action:24160006:"Leave"
                AddTalkListData(2, 24160006, -1)
                """State 9"""
                OpenConversationChoicesMenu(0)
                """State 10"""
                if GetTalkListEntryResult() == 1:
                    """State 11,18"""
                    # talk:116130000:"Ha ha ha..."
                    # talk:116130001:"I should have expected as much from Freyja!"
                    # talk:116130002:"Some things simply never occur to her."
                    # talk:116130003:"Paralyzing fear. True despair."
                    assert t416002101_x30(text2=116130000, flag9=21019321, mode4=1)
                elif GetTalkListEntryResult() == 2 or GetTalkListEntryResult() == 0:
                    """State 12"""
                    pass
            else:
                """State 6"""
                pass
        else:
            """State 15"""
            pass
    else:
        """State 3,17"""
        # talk:116131000:"That's Freyja, through and through."
        assert t416002101_x30(text2=116131000, flag9=21019319, mode4=1)
    """State 19"""
    return 0

def t416002101_x46():
    """State 0,1"""
    SetEventFlag(21012720, FlagState.On)
    """State 2"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 3"""
    SetEventFlag(21012720, FlagState.Off)
    """State 4"""
    return 0

