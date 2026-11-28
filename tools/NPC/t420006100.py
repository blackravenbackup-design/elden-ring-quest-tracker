# -*- coding: utf-8 -*-
def t420006100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t420006100_x7(flag3=4503, flag4=4501, flag5=4502, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z2=1, z3=1000000, z4=1000000, z5=1000000,
                  mode1=1, mode2=1)
    Quit()

def t420006100_1000():
    """State 0,2,3"""
    assert t420006100_x37()
    """State 1"""
    EndMachine(1000)
    Quit()

def t420006100_2000():
    """State 0,2,3"""
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    assert t420006100_x45()
    """State 1"""
    EndMachine(2000)
    Quit()

def t420006100_x0(actionbutton1=6000, flag7=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000, flag6=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag7) or GetEventFlag(flag13) or GetEventFlag(flag14) or GetEventFlag(flag15) or
                GetEventFlag(flag16))
        """State 4"""
        assert not GetEventFlag(flag6)
        """State 2"""
        if (GetEventFlag(flag6) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag7) and not GetEventFlag(flag13) and not GetEventFlag(flag14)
            and not GetEventFlag(flag15) and not GetEventFlag(flag16))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t420006100_x1():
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

def t420006100_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t420006100_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t420006100_x4(action1=_):
    """State 0,1"""
    OpenGenericDialog(DialogBoxType.CenterBottom1, action1, DialogResult.Left, DialogBoxStyle.OrnateNoOptions, 1)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    return 0

def t420006100_x5(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t420006100_x21()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t420006100_x1()
    else:
        """State 4,7"""
        call = t420006100_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t420006100_x1()
    """State 9"""
    return 0

def t420006100_x6():
    """State 0,1"""
    assert t420006100_x1()
    """State 2"""
    return 0

def t420006100_x7(flag3=4503, flag4=4501, flag5=4502, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z2=1, z3=1000000, z4=1000000, z5=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t420006100_x24(flag3=flag3, flag4=flag4, flag5=flag5, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9,
                              flag10=flag10, z2=z2, z3=z3, z4=z4, z5=z5, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t420006100_x23()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t420006100_x8(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag6=6000, flag7=6001, flag8=6000,
                  flag9=6000, flag10=6000, z2=1, z3=1000000, z4=1000000, z5=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t420006100_x11(actionbutton1=actionbutton1, flag6=flag6, flag7=flag7, z3=z3, z4=z4, z5=z5)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t420006100_x15(val1=val1, z2=z2)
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
            call = t420006100_x17(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t420006100_x28() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t420006100_x13(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t420006100_x9(val2=10, val3=12):
    """State 0,1"""
    call = t420006100_x19(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t420006100_x5(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t420006100_x10(flag3=4503, val2=10, val3=12):
    """State 0,8"""
    assert t420006100_x36()
    """State 1"""
    if GetEventFlag(flag3):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t420006100_x22()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t420006100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t420006100_x11(actionbutton1=6000, flag6=6000, flag7=6001, z3=1000000, z4=1000000, z5=1000000):
    """State 0,1"""
    call = t420006100_x12(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t420006100_x0(actionbutton1=actionbutton1, flag7=flag7, flag13=6000, flag14=6000, flag15=6000,
                flag16=6000, flag6=flag6))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t420006100_x12(machine1=_, val6=_):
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

def t420006100_x13(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t420006100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t420006100_x14()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t420006100_x29()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t420006100_x14():
    """State 0,1"""
    assert t420006100_x12(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t420006100_x15(val1=5, z2=1):
    """State 0,2"""
    assert t420006100_x25()
    """State 1"""
    call = t420006100_x16()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t420006100_x27()
    """State 4"""
    return 0

def t420006100_x16():
    """State 0,1"""
    assert t420006100_x12(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t420006100_x17(val5=12):
    """State 0,1"""
    call = t420006100_x18()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t420006100_x28()
    """State 3"""
    return 0

def t420006100_x18():
    """State 0,1"""
    assert t420006100_x12(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t420006100_x19(val2=10, val3=12):
    """State 0,5"""
    assert t420006100_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t420006100_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t420006100_x30()
    """Unused"""
    """State 6"""
    return 0

def t420006100_x20():
    """State 0,2"""
    call = t420006100_x12(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t420006100_x21():
    """State 0,1"""
    assert t420006100_x12(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t420006100_x22():
    """State 0,1"""
    assert t420006100_x12(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t420006100_x23():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t420006100_x24(flag3=4503, flag4=4501, flag5=4502, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z2=1, z3=1000000, z4=1000000, z5=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t420006100_x8(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10, z2=z2, z3=z3, z4=z4,
                             z5=z5, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag3):
            """State 3"""
            Label('L0')
            call = t420006100_x10(flag3=flag3, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag4) or GetEventFlag(flag5):
            """State 2"""
            call = t420006100_x9(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag3):
                Goto('L0')
            elif not GetEventFlag(flag4) and not GetEventFlag(flag5):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t420006100_x35() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t420006100_x25():
    """State 0,1"""
    assert t420006100_x26()
    """State 2"""
    return 0

def t420006100_x26():
    """State 0,1"""
    assert t420006100_x12(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t420006100_x27():
    """State 0,1"""
    call = t420006100_x12(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t420006100_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t420006100_x28():
    """State 0,1"""
    call = t420006100_x12(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t420006100_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t420006100_x29():
    """State 0,1"""
    call = t420006100_x12(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t420006100_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t420006100_x30():
    """State 0,1"""
    call = t420006100_x12(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t420006100_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t420006100_x31(text2=_, flag12=_, mode4=1):
    """State 0,5"""
    assert t420006100_x2() and CheckSpecificPersonTalkHasEnded(0)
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
    SetEventFlag(flag12, FlagState.On)
    """State 6"""
    return 0

def t420006100_x32(text1=_, flag11=_, mode3=1):
    """State 0,5"""
    assert t420006100_x33() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag11, FlagState.On)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 4"""
    if mode3 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t420006100_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t420006100_x34():
    """State 0,1"""
    assert t420006100_x12(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t420006100_x35():
    """State 0,1"""
    assert t420006100_x1()
    """State 2"""
    return 0

def t420006100_x36():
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

def t420006100_x37():
    """State 0,7"""
    if not GetEventFlag(2051459217):
        """State 8,1"""
        if GetEventFlag(2053460600) and GetEventFlag(2050400600):
            """State 2,10"""
            def WhilePaused():
                RequestAnimationIf(not GetEventFlag(2051452718), 90300, -1)
                RequestAnimationIf(GetEventFlag(2051452718), 90305, -1)
            assert t420006100_x39()
        else:
            """State 3,4"""
            if GetEventFlag(2050400600) or GetEventFlag(2053460600):
                """State 5,11"""
                def WhilePaused():
                    RequestAnimationIf(not GetEventFlag(2051452718), 90300, -1)
                    RequestAnimationIf(GetEventFlag(2051452718), 90305, -1)
                assert t420006100_x40()
            else:
                """State 6,12"""
                def WhilePaused():
                    RequestAnimationIf(not GetEventFlag(2051452718), 90300, -1)
                    RequestAnimationIf(GetEventFlag(2051452718), 90305, -1)
                assert t420006100_x41()
    else:
        """State 9,13"""
        def WhilePaused():
            RequestAnimation(90310, -1)
        assert t420006100_x43()
    """State 14"""
    return 0

def t420006100_x38():
    """State 0"""
    while True:
        """State 20"""
        # actionbutton:6000:"Talk"
        call = t420006100_x0(actionbutton1=6000, flag7=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000,
                             flag6=6000)
        if call.Done():
            break
        elif (not GetEventFlag(2051452711) and not GetEventFlag(2051452712) and GetEventFlag(2051459209) and GetEventFlag(2051452713)
              and GetDistanceToPlayer() < 50):
            """State 11,1"""
            SetEventFlag(2051452711, FlagState.On)
            """State 14"""
            SetEventFlag(2051452718, FlagState.On)
            """State 21"""
            # talk:120040000:"Oh my, you poor thing."
            # talk:120040001:"Another bad dream, Yuri?"
            # talk:120040002:"Put that rotten thing out of your mind."
            # talk:120040003:"That tangled mess can't hurt you."
            assert t420006100_x32(text1=120040000, flag11=2051459225, mode3=1)
        elif (not GetEventFlag(2051452711) and not GetEventFlag(2051452712) and GetEventFlag(2051459210) and GetEventFlag(2051452714)
              and GetDistanceToPlayer() < 50):
            """State 12,10"""
            SetEventFlag(2051452711, FlagState.On)
            """State 2"""
            if GetEventFlag(2051459230):
                """State 3,22"""
                # talk:120120000:"Forgive me."
                # talk:120120001:"I failed you. Failed to birth you whole."
                # talk:120120002:"But it won't be long now."
                # talk:120120003:"I will soon be a mother. I will give you new life."
                # talk:120120004:"I assure you, you will have life."
                assert t420006100_x32(text1=120120000, flag11=2051459238, mode3=1)
            else:
                """State 4,15"""
                if not GetEventFlag(2051459234):
                    """State 16,23"""
                    # talk:120075000:"Forgive me."
                    # talk:120075001:"I failed you. Failed to birth you whole."
                    # talk:120075002:"I was not ready to be your mother."
                    # talk:120075003:"But I can still stay here, nice and close."
                    # talk:120075004:"For now, my dear, sleep soundly..."
                    assert t420006100_x32(text1=120075000, flag11=2051459234, mode3=1)
                else:
                    """State 17"""
                    continue
        elif (GetEventFlag(2051452711) and not GetEventFlag(2051452712) and (GetEventFlag(2051459209) or GetEventFlag(2051459210))
              and CheckSpecificPersonTalkHasEnded(0)):
            """State 13,7"""
            SetEventFlag(2051459209, FlagState.Off)
            """State 8"""
            SetEventFlag(2051459210, FlagState.Off)
            """State 9"""
            SetEventFlag(2051452711, FlagState.Off)
            """State 6"""
            SetEventFlag(2051452712, FlagState.On)
            continue
        """State 5"""
        if CheckSpecificPersonTalkHasEnded(0):
            """State 19"""
            pass
        elif GetDistanceToPlayer() > 54:
            """State 18,24"""
            assert t420006100_x33()
    """State 25"""
    return 0

def t420006100_x39():
    """State 0,1"""
    if not GetEventFlag(2051459235) and not GetEventFlag(2051459237):
        """State 2,7"""
        if GetEventFlag(2051459231) or GetEventFlag(2051459239):
            """State 8,13"""
            # talk:120100000:"Mm. Hello there."
            # talk:120100001:"I heard another sound, coloured by your essence."
            # talk:120100002:"Simply exhilarating, I must say."
            # talk:120100003:"The stars are dark tonight."
            # talk:120100004:"But rest assured, this is no ill omen."
            # talk:120100005:"On the contrary. I believe that this portends a magnificent starry cascade."
            # talk:120100006:"Now, take this, my final gift to you."
            # talk:120100007:"May you join the glimmering stars above."
            assert t420006100_x31(text2=120100000, flag12=2051459235, mode4=1)
        else:
            """State 9,17"""
            # talk:120101000:"Mm. Hello there."
            # talk:120101001:"The exalted timbre of the bells has reached these ears of mine."
            # talk:120101002:"Twice, now. How very exhilarating, indeed."
            # talk:120101003:"The stars are dark tonight."
            # talk:120101004:"But rest assured, this is no ill omen."
            # talk:120101005:"On the contrary. I believe that this portends a magnificent starry cascade."
            # talk:120101006:"Now, take this, my final gift to you."
            # talk:120101007:"May you join the glimmering stars above."
            assert t420006100_x31(text2=120101000, flag12=2051459237, mode4=1)
        """State 5"""
        SetEventFlag(2051459247, FlagState.On)
        """State 4"""
        SetEventFlag(2051452717, FlagState.On)
        """State 6"""
        SetUpdateDistance(30)
        """State 19"""
        assert t420006100_x47()
        """State 10"""
        if not GetEventFlag(2051459208):
            """State 11,18"""
            # lot:106630:Ruins Map (2nd)
            assert t420006100_x3(lot1=106630) and not IsMenuOpen(MenuType.Bonfire)
        else:
            """State 12,16"""
            # lot:106620:Ruins Map (3rd)
            assert t420006100_x3(lot1=106620) and not IsMenuOpen(MenuType.Bonfire)
    else:
        """State 3,15"""
        # talk:120102000:"Oh, yes. I believe I can feel it brewing."
        # talk:120102001:"This evening is a sign, of a greater night to come."
        assert t420006100_x31(text2=120102000, flag12=2051459236, mode4=1)
        """State 14"""
        assert t420006100_x42()
    """State 20"""
    return 0

def t420006100_x40():
    """State 0,1"""
    if not GetEventFlag(2051459231) and not GetEventFlag(2051459239):
        """State 2,5"""
        if GetEventFlag(2050400600):
            """State 6,20"""
            # talk:120070000:"Oh, there you are."
            # talk:120070001:"The exalted timbre of the bell has reached these ears of mine."
            # talk:120070002:"Gracious, the starry sky is wondrous tonight indeed."
            # talk:120070003:"Only your fate shines brighter."
            # talk:120070004:"Now, these are for you."
            assert t420006100_x31(text2=120070000, flag12=2051459231, mode4=1)
        else:
            """State 7,24"""
            # talk:120071000:"Oh, there you are."
            # talk:120071001:"The exalted timbre of the bell has reached these ears of mine."
            # talk:120071002:"Gracious, the starry sky is wondrous tonight indeed."
            # talk:120071003:"Only your fate shines brighter."
            # talk:120071004:"But fate can be a strange thing indeed."
            # talk:120071005:"The hanging bell you sounded was not the one on the map I gave you."
            # talk:120071006:"The bell you found was in fact, here."
            assert t420006100_x31(text2=120071000, flag12=2051459239, mode4=1)
        """State 4"""
        SetEventFlag(2051459208, FlagState.On)
        """State 14"""
        SetEventFlag(2051452716, FlagState.On)
        """State 15"""
        SetUpdateDistance(30)
        """State 28"""
        assert t420006100_x46()
        """State 26"""
        # lot:106610:Ruins Map (2nd)
        assert t420006100_x3(lot1=106610) and not IsMenuOpen(MenuType.Bonfire)
        """State 19"""
        Label('L0')
        """State 16"""
        if GetEventFlag(2050400600):
            """State 17,21"""
            # talk:120070100:"Think nothing of it."
            # talk:120070101:"I have made my decision to be of help."
            # talk:120070102:"May the gleaming stars guide you evermore."
            assert t420006100_x31(text2=120070100, flag12=2051459232, mode4=1)
            """State 22"""
            Label('L1')
            assert t420006100_x42()
        else:
            """State 18,27"""
            # talk:120071100:"Please, take a second look at the original map."
            # talk:120071101:"And may the gleaming stars guide you evermore."
            assert t420006100_x31(text2=120071100, flag12=2051459232, mode4=1)
            Goto('L1')
    else:
        """State 3,11"""
        if not GetEventFlag(2051459232):
            """State 13"""
            Goto('L0')
        else:
            """State 12,8"""
            if not GetEventFlag(2051459216) or GetEventFlag(2051459241):
                """State 9,23"""
                # talk:120072000:"Oh, hello. Is something the matter?"
                assert t420006100_x31(text2=120072000, flag12=2051459233, mode4=1)
                Goto('L1')
            else:
                """State 10,25"""
                # talk:120077000:"Hmm?"
                # talk:120077001:"Did you espy something unsightly, perchance?"
                # talk:120077002:"Well, put it out of your mind."
                # talk:120077003:"The stars will reveal the truth, in time."
                # talk:120077004:"Free yourself of any misconceptions, lest they bring woe upon the both of us."
                assert t420006100_x31(text2=120077000, flag12=2051459241, mode4=1)
    """State 29"""
    return 0

def t420006100_x41():
    """State 0,1"""
    if not GetEventFlag(2051459220):
        """State 2,14"""
        # talk:120010000:"Well. We don't often receive visitors."
        # talk:120010001:"I am Ymir. Welcome, to Manus Metyr."
        # talk:120010002:"It is a pleasure to have you."
        # talk:120010003:"In lands so forsaken as these, chance encounters are precious indeed."
        # talk:120010004:"Seeing that we have convened here on this day,"
        # talk:120010005:"allow me to mark the occasion with a modest offering."
        assert t420006100_x31(text2=120010000, flag12=2051459220, mode4=1) and CheckSpecificPersonTalkHasEnded(0)
        """State 7"""
        SetEventFlag(2051459205, FlagState.On)
        """State 8"""
        SetEventFlag(2051459246, FlagState.On)
        """State 9"""
        SetEventFlag(2051452715, FlagState.On)
        """State 10"""
        SetUpdateDistance(30)
        """State 18"""
        # lot:106600:Hole-Laden Necklace
        assert t420006100_x3(lot1=106600) and not IsMenuOpen(MenuType.Bonfire)
    else:
        """State 3,4"""
        if not GetEventFlag(2051459221):
            """State 5,16"""
            # talk:120020000:"The map I gave you charts the site of a hallowed ruin."
            # talk:120020001:"It is said that after sounding the hanging bell there..."
            # talk:120020002:"One's fate will be guided by the stars."
            # talk:120020003:"I only wish to be of service."
            # talk:120020004:"To help those who fight for their purpose."
            # talk:120020005:"I'm not mistaken am I? I can see it in your eyes."
            # talk:120020006:"You are a fighter, are you not?"
            assert t420006100_x31(text2=120020000, flag12=2051459221, mode4=1)
        else:
            """State 6,11"""
            if not GetEventFlag(2051459218):
                """State 12,17"""
                # talk:120025000:"Is something the matter?"
                # talk:120025001:"I've given you a map to the hallowed ruin..."
                # talk:120025002:"Oh, I suppose you expect a lesson of me, do you."
                # talk:120025003:"I know the feeling. Those with purpose are nothing if not ravenous..."
                # talk:120025004:"For power. For truth."
                assert t420006100_x31(text2=120025000, flag12=2051459218, mode4=1)
            else:
                """State 13,19"""
                # talk:120026000:"Is something the matter?"
                # talk:120026001:"Here to squeeze another lesson out of me?"
                assert t420006100_x31(text2=120026000, flag12=2051459222, mode4=1)
            """State 15"""
            assert t420006100_x42()
    """State 20"""
    return 0

def t420006100_x42():
    """State 0"""
    while True:
        """State 4"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 3"""
        # action:24201000:"Study sorcery"
        AddTalkListData(1, 24201000, -1)
        # action:24201001:"Ask about glintstone sorcery"
        AddTalkListDataIf(not GetEventFlag(2051459226), 2, 24201001, -1)
        # action:24201002:"Ask about the knight in black armor"
        AddTalkListDataIf(not GetEventFlag(2051459227) and GetEventFlag(2051459726), 3, 24201002, -1)
        # action:24201003:"Ask about the nature of the world"
        AddTalkListDataIf(not GetEventFlag(2051459228) and (GetEventFlag(2051459208) or GetEventFlag(2051459247)),
                          4, 24201003, -1)
        # action:24201004:"Ask about Miquella"
        AddTalkListDataIf(not GetEventFlag(2051459229) and GetEventFlag(2051459228), 5, 24201004, -1)
        # action:24201005:"Ask about the nature of the world"
        AddTalkListDataIf(not GetEventFlag(2051459230) and GetEventFlag(2051459247) and GetEventFlag(2051459229),
                          6, 24201005, -1)
        # action:24201006:"Leave"
        AddTalkListData(7, 24201006, -1)
        """State 2"""
        ShowShopMessage(TalkOptionsType.Regular)
        """State 1"""
        if GetTalkListEntryResult() == 1:
            """State 5,12"""
            OpenRegularShop(102300, 102310)
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            continue
        elif GetTalkListEntryResult() == 2:
            """State 6,29"""
            if ComparePlayerStat(PlayerStat.Intelligence, CompareType.GreaterOrEqual, 20):
                """State 30,44"""
                assert t420006100_x66()
                """State 28"""
                if GetEventFlag(2051452737):
                    """State 25,31,42"""
                    # talk:120050100:"I, too, am a glintstone sorcerer."
                    # talk:120050101:"We study the stars, and examine the life therein."
                    # talk:120050102:"Are you familiar with our findings?"
                    # talk:120050103:"Long ago, we began as stardust, born of a great rupture far across the skies."
                    # talk:120050104:"We, too, are children of the Greater Will."
                    # talk:120050105:"Is that not divine? Is that not sublime?"
                    # talk:120050106:"...and yet, none can fathom its implications, its utter brilliance!"
                    assert t420006100_x31(text2=120050100, flag12=2051459226, mode4=1)
                    Goto('L0')
                else:
                    """State 24"""
                    pass
            else:
                """State 33"""
                pass
            """State 32,34"""
            # talk:120050000:"I am a glintstone sorcerer."
            # talk:120050001:"We study the stars, and examine the life therein."
            # talk:120050002:"Are you familiar with our findings?"
            # talk:120050003:"Long ago, we began as stardust, born of a great rupture far across the skies."
            # talk:120050004:"We, too, are children of the Greater Will."
            # talk:120050005:"Is that not divine? Is that not sublime?"
            # talk:120050006:"...and yet, none can fathom its implications, its utter brilliance!"
            assert t420006100_x31(text2=120050000, flag12=2051459226, mode4=1)
        elif GetTalkListEntryResult() == 3:
            """State 7,35"""
            # talk:120060000:"Ah, you met Jolán?"
            # talk:120060001:"Well, I hope that she behaved, at least."
            # talk:120060002:"The poor girl has overcome grave misfortune."
            # talk:120060003:"Her tongue can be sharp at the best of times,"
            # talk:120060004:"but don't think that makes her a bad person."
            # talk:120060005:"Mm. It's no surprise her little sister too, has a heart of gold."
            assert t420006100_x31(text2=120060000, flag12=2051459227, mode4=1)
        elif GetTalkListEntryResult() == 4:
            """State 8,36"""
            # talk:120080000:"I fear that you have borne witness to the whole of it."
            # talk:120080001:"The conceits—the hypocrisy—of the world built upon the Erdtree. The follies of men. Their bitter suffering."
            # talk:120080002:"Is there no hope for redemption?"
            # talk:120080003:"The answer, sadly, is clear."
            # talk:120080004:"There never was any hope. They were each of them defective. Unhinged, from the start."
            # talk:120080005:"Marika herself. And the fingers that guided her."
            # talk:120080006:"And this is what troubles me."
            # talk:120080007:"No matter our efforts, if the roots are rotten,"
            # talk:120080008:"...then we have little recourse."
            assert t420006100_x31(text2=120080000, flag12=2051459228, mode4=1)
        elif GetTalkListEntryResult() == 5:
            """State 9,37"""
            # talk:120090000:"Ever-young Miquella saw things for what they were."
            # talk:120090001:"He knew that his bloodline was tainted. His roots mired in madness."
            # talk:120090002:"A tragedy if ever there was one."
            # talk:120090003:"That he would feel compelled to renounce everything."
            # talk:120090004:"When the blame...lay squarely with the mother."
            assert t420006100_x31(text2=120090000, flag12=2051459229, mode4=1)
        elif GetTalkListEntryResult() == 6:
            """State 10,38"""
            # talk:120110000:"Do you recall what I said?"
            # talk:120110001:"That Marika, and the fingers that guided her, were unsound from the start."
            # talk:120110002:"Well, the truth lies deeper still."
            # talk:120110003:"It is their mother who is damaged and unhinged."
            # talk:120110004:"The fingers are but unripe children. Victims in their own right."
            # talk:120110005:"We all need a mother, do we not?"
            # talk:120110006:"A new mother, a true mother, who will not give birth to further malady."
            assert t420006100_x31(text2=120110000, flag12=2051459230, mode4=1)
        elif GetTalkListEntryResult() == 0 or GetTalkListEntryResult() == 7:
            """State 11,18"""
            if not GetEventFlag(2051459247):
                """State 22,19"""
                if not GetEventFlag(2051459231) and not GetEventFlag(2051459239):
                    """State 20,14"""
                    if not GetEventFlag(2051459223):
                        """State 15,39"""
                        # talk:120030000:"Oh, yes."
                        # talk:120030001:"Do mind your feet around the church."
                        # talk:120030002:"You wouldn't want to hurt the little boy."
                        assert t420006100_x31(text2=120030000, flag12=2051459223, mode4=1)
                    else:
                        """State 16"""
                        pass
                else:
                    """State 21,40"""
                    # talk:120073000:"May the gleaming stars guide you evermore."
                    assert t420006100_x31(text2=120073000, flag12=2051459224, mode4=1)
            else:
                """State 23,41"""
                # talk:120103000:"May you join the glimmering stars above."
                assert t420006100_x31(text2=120103000, flag12=2051459219, mode4=1)
            """State 17,45"""
            return 0
        """State 13"""
        Label('L0')
    """Unused"""
    """State 26"""
    Label('L1')
    Quit()
    """State 27"""
    Label('L2')
    Quit()
    """State 43"""
    call = t420006100_x48()
    if call.Get() == 0:
        Goto('L2')
    elif call.Done():
        Goto('L1')

def t420006100_x43():
    """State 0,1"""
    if GetEventFlag(2051459230):
        """State 2,4"""
        # talk:120121000:"Please, will you allow the two of us this time alone?"
        # talk:120121001:"It isn't much to ask."
        assert t420006100_x31(text2=120121000, flag12=2051459242, mode4=1)
    else:
        """State 3,5"""
        # talk:120076000:"I will return shortly."
        # talk:120076001:"Please, allow the two of us a moment alone."
        assert t420006100_x31(text2=120076000, flag12=2051459240, mode4=1)
    """State 6"""
    return 0

def t420006100_x44(flag1=_, flag2=_, z1=17, action1=_):
    """State 0,1"""
    SetEventFlag(flag1, FlagState.On)
    """State 2"""
    SetEventFlag(flag2, FlagState.Off)
    """State 3"""
    SetUpdateDistance(z1)
    """State 4"""
    assert t420006100_x4(action1=action1)
    """State 5"""
    return 0

def t420006100_x45():
    """State 0"""
    while True:
        """State 4"""
        call = t420006100_x38()
        if call.Done():
            break
        elif (GetEventFlag(2051452715) and not GetEventFlag(2051459243) and not IsMenuOpen(MenuType.Bonfire) and
              GetCurrentStateElapsedFrames() > 1):
            """State 1,5"""
            # action:24142000:"Map to old ruins received.\nCheck in inventory."
            assert t420006100_x44(flag1=2051459243, flag2=2051452715, z1=17, action1=24142000)
        elif (GetEventFlag(2051452716) and not GetEventFlag(2051459244) and not IsMenuOpen(MenuType.Bonfire) and
              GetCurrentStateElapsedFrames() > 1):
            """State 2,6"""
            # action:24142001:"Map to old ruins received.\nCheck in inventory."
            assert t420006100_x44(flag1=2051459244, flag2=2051452716, z1=17, action1=24142001)
        elif (GetEventFlag(2051452717) and not GetEventFlag(2051459245) and not IsMenuOpen(MenuType.Bonfire) and
              GetCurrentStateElapsedFrames() > 1):
            """State 3,7"""
            # action:24142002:"Map to old ruins received.\nCheck in inventory."
            assert t420006100_x44(flag1=2051459245, flag2=2051452717, z1=17, action1=24142002)
    """State 8"""
    return 0

def t420006100_x46():
    """State 0,1"""
    if not GetEventFlag(2051452718):
        """State 2,4"""
        SetEventFlag(2051459202, FlagState.On)
    else:
        """State 3,5"""
        SetEventFlag(2051459201, FlagState.On)
    """State 6"""
    return 0

def t420006100_x47():
    """State 0,1"""
    if not GetEventFlag(2051452718):
        """State 2,4"""
        SetEventFlag(2051459249, FlagState.On)
    else:
        """State 3,5"""
        SetEventFlag(2051459248, FlagState.On)
    """State 6"""
    return 0

def t420006100_x48():
    """State 0,1"""
    if ComparePlayerStat(PlayerStat.Intelligence, CompareType.GreaterOrEqual, 20):
        """State 2,35"""
        call = t420006100_x49()
        if call.Get() == 0:
            pass
        elif call.Get() == 1:
            """State 5,36"""
            call = t420006100_x50()
            if call.Get() == 0:
                pass
            elif call.Get() == 1:
                """State 8,39"""
                call = t420006100_x53()
                if call.Get() == 0:
                    pass
                elif call.Get() == 1:
                    """State 9,40"""
                    call = t420006100_x56()
                    if call.Get() == 0:
                        pass
                    elif call.Get() == 1:
                        """State 10,41"""
                        call = t420006100_x59()
                        if call.Get() == 0:
                            pass
                        elif call.Get() == 1:
                            """State 11,42"""
                            call = t420006100_x62()
                            if call.Get() == 0:
                                pass
                            elif call.Done():
                                """State 12"""
                                Goto('L8')
                        elif call.Get() == 2:
                            """State 34,46"""
                            Label('L0')
                            call = t420006100_x63()
                            if call.Get() == 0:
                                pass
                            elif call.Done():
                                """State 16"""
                                Goto('L8')
                        elif call.Done():
                            """State 33,50"""
                            Label('L1')
                            call = t420006100_x64()
                            if call.Get() == 0:
                                pass
                            elif call.Done():
                                """State 26"""
                                Goto('L8')
                    elif call.Get() == 2:
                        """State 32,45"""
                        Label('L2')
                        call = t420006100_x60()
                        if call.Get() == 0:
                            pass
                        elif call.Done():
                            """State 17"""
                            Goto('L0')
                    elif call.Done():
                        """State 31,49"""
                        Label('L3')
                        call = t420006100_x61()
                        if call.Get() == 0:
                            pass
                        elif call.Get() == 2:
                            """State 25"""
                            Goto('L0')
                        elif call.Done():
                            """State 24"""
                            Goto('L1')
                elif call.Get() == 2:
                    """State 30,44"""
                    Label('L4')
                    call = t420006100_x57()
                    if call.Get() == 0:
                        pass
                    elif call.Done():
                        """State 15"""
                        Goto('L2')
                elif call.Done():
                    """State 29,48"""
                    Label('L5')
                    call = t420006100_x58()
                    if call.Get() == 0:
                        pass
                    elif call.Get() == 2:
                        """State 22"""
                        Goto('L2')
                    elif call.Done():
                        """State 23"""
                        Goto('L3')
            elif call.Get() == 2:
                """State 28,43"""
                Label('L6')
                call = t420006100_x54()
                if call.Get() == 0:
                    pass
                elif call.Done():
                    """State 14"""
                    Goto('L4')
            elif call.Done():
                """State 27,47"""
                Label('L7')
                call = t420006100_x55()
                if call.Get() == 0:
                    pass
                elif call.Get() == 2:
                    """State 20"""
                    Goto('L4')
                elif call.Done():
                    """State 21"""
                    Goto('L5')
        elif call.Get() == 2:
            """State 6,37"""
            call = t420006100_x51()
            if call.Get() == 0:
                pass
            elif call.Done():
                """State 13"""
                Goto('L6')
        elif call.Get() == 3:
            """State 7,38"""
            call = t420006100_x52()
            if call.Get() == 0:
                pass
            elif call.Get() == 2:
                """State 18"""
                Goto('L6')
            elif call.Done():
                """State 19"""
                Goto('L7')
        """State 4,51"""
        return 0
    else:
        """State 3"""
        pass
    """State 52"""
    Label('L8')
    return 1

def t420006100_x49():
    """State 0,1"""
    # goods:4000:Glintstone Pebble
    # goods:4001:Great Glintstone Shard
    # goods:4010:Swift Glintstone Shard
    # goods:4020:Glintstone Cometshard
    # goods:4021:Comet
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4000, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4000, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4001, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4001, CompareType.GreaterOrEqual, 1, True) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4010, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4010, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4020, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4020, CompareType.GreaterOrEqual, 1, True) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4021, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4021, CompareType.GreaterOrEqual, 1, True)):
        pass
    else:
        """State 8"""
        # goods:4030:Shard Spiral
        # goods:4040:Glintstone Stars
        # goods:4050:Star Shower
        # goods:4060:Crystal Barrage
        # goods:4070:Glintstone Arc
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4030, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4030, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4040, CompareType.GreaterOrEqual,
            1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4040, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4050, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4050, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4060, CompareType.GreaterOrEqual,
            1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4060, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4070, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4070, CompareType.GreaterOrEqual, 1, True)):
            pass
        else:
            """State 85"""
            # goods:4080:Cannon of Haima
            # goods:4090:Crystal Burst
            # goods:4100:Shatter Earth
            # goods:4110:Rock Blaster
            # goods:4120:Gavel of Haima
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4080, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4080, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4090,
                CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4090, CompareType.GreaterOrEqual,
                1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4100, CompareType.GreaterOrEqual, 1, False)
                or ComparePlayerInventoryNumber(ItemType.Goods, 4100, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
                4110, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4110,
                CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4120, CompareType.GreaterOrEqual,
                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4120, CompareType.GreaterOrEqual, 1,
                True)):
                pass
            else:
                """State 86"""
                # goods:4130:Terra Magica
                # goods:4140:Starlight
                # goods:4460:Scholar's Armament
                # goods:4470:Scholar's Shield
                # goods:4630:Thops's Barrier
                if (ComparePlayerInventoryNumber(ItemType.Goods, 4130, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4130, CompareType.GreaterOrEqual, 1, True) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4140, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4140, CompareType.GreaterOrEqual, 1, True) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4460, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4460, CompareType.GreaterOrEqual, 1, True) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4470, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4470, CompareType.GreaterOrEqual, 1, True) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4630, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4630, CompareType.GreaterOrEqual, 1, True)):
                    pass
                else:
                    """State 9,88"""
                    return 1
    """State 7,10"""
    # goods:4000:Glintstone Pebble
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4000, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4000, CompareType.GreaterOrEqual, 1, True)):
        """State 2,3"""
        # goods:4001:Great Glintstone Shard
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4001, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4001, CompareType.GreaterOrEqual, 1, True)):
            """State 4,5"""
            # goods:4010:Swift Glintstone Shard
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4010, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4010, CompareType.GreaterOrEqual, 1, True)):
                pass
            else:
                """State 66"""
                Label('L0')
                # goods:4020:Glintstone Cometshard
                if (ComparePlayerInventoryNumber(ItemType.Goods, 4020, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4020, CompareType.GreaterOrEqual, 1, True)):
                    pass
                else:
                    """State 67"""
                    Label('L1')
                    # goods:4021:Comet
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4021, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 4021, CompareType.GreaterOrEqual, 1, True)):
                        pass
                    else:
                        """State 68"""
                        Label('L2')
                        # goods:4030:Shard Spiral
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4030, CompareType.GreaterOrEqual, 1, False)
                            or ComparePlayerInventoryNumber(ItemType.Goods, 4030, CompareType.GreaterOrEqual, 1,
                            True)):
                            pass
                        else:
                            """State 69"""
                            Label('L3')
                            # goods:4040:Glintstone Stars
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4040, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4040, CompareType.GreaterOrEqual,
                                1, True)):
                                pass
                            else:
                                """State 70"""
                                Label('L4')
                                # goods:4050:Star Shower
                                if (ComparePlayerInventoryNumber(ItemType.Goods, 4050, CompareType.GreaterOrEqual,
                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4050, CompareType.GreaterOrEqual,
                                    1, True)):
                                    pass
                                else:
                                    """State 71"""
                                    Label('L5')
                                    # goods:4060:Crystal Barrage
                                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4060, CompareType.GreaterOrEqual,
                                        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4060, CompareType.GreaterOrEqual,
                                        1, True)):
                                        pass
                                    else:
                                        """State 72"""
                                        Label('L6')
                                        # goods:4070:Glintstone Arc
                                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4070, CompareType.GreaterOrEqual,
                                            1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4070, CompareType.GreaterOrEqual,
                                            1, True)):
                                            pass
                                        else:
                                            """State 73"""
                                            Label('L7')
                                            # goods:4080:Cannon of Haima
                                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4080, CompareType.GreaterOrEqual,
                                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4080,
                                                CompareType.GreaterOrEqual, 1, True)):
                                                pass
                                            else:
                                                """State 74"""
                                                Label('L8')
                                                # goods:4090:Crystal Burst
                                                if (ComparePlayerInventoryNumber(ItemType.Goods, 4090, CompareType.GreaterOrEqual,
                                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4090,
                                                    CompareType.GreaterOrEqual, 1, True)):
                                                    pass
                                                else:
                                                    """State 75"""
                                                    Label('L9')
                                                    # goods:4100:Shatter Earth
                                                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4100, CompareType.GreaterOrEqual,
                                                        1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                        4100, CompareType.GreaterOrEqual, 1, True)):
                                                        pass
                                                    else:
                                                        """State 76"""
                                                        Label('L10')
                                                        # goods:4110:Rock Blaster
                                                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4110,
                                                            CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                            4110, CompareType.GreaterOrEqual, 1, True)):
                                                            pass
                                                        else:
                                                            """State 77"""
                                                            Label('L11')
                                                            # goods:4120:Gavel of Haima
                                                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4120,
                                                                CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                4120, CompareType.GreaterOrEqual, 1, True)):
                                                                pass
                                                            else:
                                                                """State 78"""
                                                                Label('L12')
                                                                # goods:4130:Terra Magica
                                                                if (ComparePlayerInventoryNumber(ItemType.Goods,
                                                                    4130, CompareType.GreaterOrEqual, 1, False)
                                                                    or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                    4130, CompareType.GreaterOrEqual, 1, True)):
                                                                    pass
                                                                else:
                                                                    """State 79"""
                                                                    Label('L13')
                                                                    # goods:4140:Starlight
                                                                    if (ComparePlayerInventoryNumber(ItemType.Goods,
                                                                        4140, CompareType.GreaterOrEqual, 1, False)
                                                                        or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                        4140, CompareType.GreaterOrEqual, 1, True)):
                                                                        pass
                                                                    else:
                                                                        """State 80"""
                                                                        Label('L14')
                                                                        # goods:4460:Scholar's Armament
                                                                        if (ComparePlayerInventoryNumber(ItemType.Goods,
                                                                            4460, CompareType.GreaterOrEqual, 1, False)
                                                                            or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                            4460, CompareType.GreaterOrEqual, 1, True)):
                                                                            pass
                                                                        else:
                                                                            """State 81"""
                                                                            Label('L15')
                                                                            # goods:4470:Scholar's Shield
                                                                            if (ComparePlayerInventoryNumber(ItemType.Goods,
                                                                                4470, CompareType.GreaterOrEqual, 1, False)
                                                                                or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                                4470, CompareType.GreaterOrEqual, 1, True)):
                                                                                pass
                                                                            else:
                                                                                """State 82"""
                                                                                Label('L16')
                                                                                # goods:4630:Thops's Barrier
                                                                                if (ComparePlayerInventoryNumber(ItemType.Goods,
                                                                                    4630, CompareType.GreaterOrEqual, 1, False)
                                                                                    or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                                    4630, CompareType.GreaterOrEqual, 1, True)):
                                                                                    pass
                                                                                else:
                                                                                    """State 83"""
                                                                                    Label('L17')
                                                                                    """State 89"""
                                                                                    return 2
        else:
            """State 31"""
            Label('L18')
            # goods:4010:Swift Glintstone Shard
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4010, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4010, CompareType.GreaterOrEqual, 1, True)):
                """State 30"""
                Goto('L0')
            else:
                """State 32"""
                Label('L19')
                # goods:4020:Glintstone Cometshard
                if (ComparePlayerInventoryNumber(ItemType.Goods, 4020, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4020, CompareType.GreaterOrEqual, 1, True)):
                    """State 36"""
                    Goto('L1')
                else:
                    """State 33"""
                    Label('L20')
                    # goods:4021:Comet
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4021, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 4021, CompareType.GreaterOrEqual, 1, True)):
                        """State 37"""
                        Goto('L2')
                    else:
                        """State 34"""
                        Label('L21')
                        # goods:4030:Shard Spiral
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4030, CompareType.GreaterOrEqual, 1, False)
                            or ComparePlayerInventoryNumber(ItemType.Goods, 4030, CompareType.GreaterOrEqual, 1,
                            True)):
                            """State 38"""
                            Goto('L3')
                        else:
                            """State 35"""
                            Label('L22')
                            # goods:4040:Glintstone Stars
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4040, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4040, CompareType.GreaterOrEqual,
                                1, True)):
                                """State 39"""
                                Goto('L4')
                            else:
                                """State 40"""
                                Label('L23')
                                # goods:4050:Star Shower
                                if (ComparePlayerInventoryNumber(ItemType.Goods, 4050, CompareType.GreaterOrEqual,
                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4050, CompareType.GreaterOrEqual,
                                    1, True)):
                                    """State 41"""
                                    Goto('L5')
                                else:
                                    """State 42"""
                                    Label('L24')
                                    # goods:4060:Crystal Barrage
                                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4060, CompareType.GreaterOrEqual,
                                        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4060, CompareType.GreaterOrEqual,
                                        1, True)):
                                        """State 43"""
                                        Goto('L6')
                                    else:
                                        """State 44"""
                                        Label('L25')
                                        # goods:4070:Glintstone Arc
                                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4070, CompareType.GreaterOrEqual,
                                            1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4070, CompareType.GreaterOrEqual,
                                            1, True)):
                                            """State 45"""
                                            Goto('L7')
                                        else:
                                            """State 46"""
                                            Label('L26')
                                            # goods:4080:Cannon of Haima
                                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4080, CompareType.GreaterOrEqual,
                                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4080,
                                                CompareType.GreaterOrEqual, 1, True)):
                                                """State 56"""
                                                Goto('L8')
                                            else:
                                                """State 47"""
                                                Label('L27')
                                                # goods:4090:Crystal Burst
                                                if (ComparePlayerInventoryNumber(ItemType.Goods, 4090, CompareType.GreaterOrEqual,
                                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4090,
                                                    CompareType.GreaterOrEqual, 1, True)):
                                                    """State 57"""
                                                    Goto('L9')
                                                else:
                                                    """State 48"""
                                                    Label('L28')
                                                    # goods:4100:Shatter Earth
                                                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4100, CompareType.GreaterOrEqual,
                                                        1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                        4100, CompareType.GreaterOrEqual, 1, True)):
                                                        """State 58"""
                                                        Goto('L10')
                                                    else:
                                                        """State 49"""
                                                        Label('L29')
                                                        # goods:4110:Rock Blaster
                                                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4110,
                                                            CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                            4110, CompareType.GreaterOrEqual, 1, True)):
                                                            """State 59"""
                                                            Goto('L11')
                                                        else:
                                                            """State 50"""
                                                            Label('L30')
                                                            # goods:4120:Gavel of Haima
                                                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4120,
                                                                CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                4120, CompareType.GreaterOrEqual, 1, True)):
                                                                """State 60"""
                                                                Goto('L12')
                                                            else:
                                                                """State 51"""
                                                                Label('L31')
                                                                # goods:4130:Terra Magica
                                                                if (ComparePlayerInventoryNumber(ItemType.Goods,
                                                                    4130, CompareType.GreaterOrEqual, 1, False)
                                                                    or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                    4130, CompareType.GreaterOrEqual, 1, True)):
                                                                    """State 61"""
                                                                    Goto('L13')
                                                                else:
                                                                    """State 52"""
                                                                    Label('L32')
                                                                    # goods:4140:Starlight
                                                                    if (ComparePlayerInventoryNumber(ItemType.Goods,
                                                                        4140, CompareType.GreaterOrEqual, 1, False)
                                                                        or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                        4140, CompareType.GreaterOrEqual, 1, True)):
                                                                        """State 62"""
                                                                        Goto('L14')
                                                                    else:
                                                                        """State 53"""
                                                                        Label('L33')
                                                                        # goods:4460:Scholar's Armament
                                                                        if (ComparePlayerInventoryNumber(ItemType.Goods,
                                                                            4460, CompareType.GreaterOrEqual, 1, False)
                                                                            or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                            4460, CompareType.GreaterOrEqual, 1, True)):
                                                                            """State 63"""
                                                                            Goto('L15')
                                                                        else:
                                                                            """State 54"""
                                                                            Label('L34')
                                                                            # goods:4470:Scholar's Shield
                                                                            if (ComparePlayerInventoryNumber(ItemType.Goods,
                                                                                4470, CompareType.GreaterOrEqual, 1, False)
                                                                                or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                                4470, CompareType.GreaterOrEqual, 1, True)):
                                                                                """State 64"""
                                                                                Goto('L16')
                                                                            else:
                                                                                """State 55"""
                                                                                Label('L35')
                                                                                # goods:4630:Thops's Barrier
                                                                                if (ComparePlayerInventoryNumber(ItemType.Goods,
                                                                                    4630, CompareType.GreaterOrEqual, 1, False)
                                                                                    or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                                    4630, CompareType.GreaterOrEqual, 1, True)):
                                                                                    """State 65"""
                                                                                    Goto('L17')
                                                                                else:
                                                                                    """State 84"""
                                                                                    Label('L36')
                                                                                    """State 90"""
                                                                                    return 3
    # goods:4001:Great Glintstone Shard
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4001, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4001, CompareType.GreaterOrEqual, 1, True)):
        """State 11"""
        Goto('L18')
    # goods:4010:Swift Glintstone Shard
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4010, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4010, CompareType.GreaterOrEqual, 1, True)):
        """State 12"""
        Goto('L19')
    # goods:4020:Glintstone Cometshard
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4020, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4020, CompareType.GreaterOrEqual, 1, True)):
        """State 13"""
        Goto('L20')
    # goods:4021:Comet
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4021, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4021, CompareType.GreaterOrEqual, 1, True)):
        """State 14"""
        Goto('L21')
    # goods:4030:Shard Spiral
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4030, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4030, CompareType.GreaterOrEqual, 1, True)):
        """State 15"""
        Goto('L22')
    # goods:4040:Glintstone Stars
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4040, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4040, CompareType.GreaterOrEqual, 1, True)):
        """State 16"""
        Goto('L23')
    # goods:4050:Star Shower
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4050, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4050, CompareType.GreaterOrEqual, 1, True)):
        """State 17"""
        Goto('L24')
    # goods:4060:Crystal Barrage
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4060, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4060, CompareType.GreaterOrEqual, 1, True)):
        """State 18"""
        Goto('L25')
    # goods:4070:Glintstone Arc
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4070, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4070, CompareType.GreaterOrEqual, 1, True)):
        """State 19"""
        Goto('L26')
    # goods:4080:Cannon of Haima
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4080, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4080, CompareType.GreaterOrEqual, 1, True)):
        """State 20"""
        Goto('L27')
    # goods:4090:Crystal Burst
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4090, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4090, CompareType.GreaterOrEqual, 1, True)):
        """State 21"""
        Goto('L28')
    # goods:4100:Shatter Earth
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4100, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4100, CompareType.GreaterOrEqual, 1, True)):
        """State 22"""
        Goto('L29')
    # goods:4110:Rock Blaster
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4110, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4110, CompareType.GreaterOrEqual, 1, True)):
        """State 23"""
        Goto('L30')
    # goods:4120:Gavel of Haima
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4120, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4120, CompareType.GreaterOrEqual, 1, True)):
        """State 24"""
        Goto('L31')
    # goods:4130:Terra Magica
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4130, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4130, CompareType.GreaterOrEqual, 1, True)):
        """State 25"""
        Goto('L32')
    # goods:4140:Starlight
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4140, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4140, CompareType.GreaterOrEqual, 1, True)):
        """State 26"""
        Goto('L33')
    # goods:4460:Scholar's Armament
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4460, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4460, CompareType.GreaterOrEqual, 1, True)):
        """State 27"""
        Goto('L34')
    # goods:4470:Scholar's Shield
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4470, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4470, CompareType.GreaterOrEqual, 1, True)):
        """State 28"""
        Goto('L35')
    # goods:4630:Thops's Barrier
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4630, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4630, CompareType.GreaterOrEqual, 1, True)):
        """State 29"""
        Goto('L36')
    """State 6,87"""
    return 0

def t420006100_x50():
    """State 0,1"""
    # goods:4200:Comet Azur
    # goods:4210:Founding Rain of Stars
    # goods:4220:Stars of Ruin
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4200, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4210, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4220, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4200, CompareType.GreaterOrEqual, 1, True) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4210, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
        4220, CompareType.GreaterOrEqual, 1, True)):
        pass
    else:
        Goto('L2')
    """State 2,5"""
    # goods:4200:Comet Azur
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4200, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4200, CompareType.GreaterOrEqual, 1, True)):
        """State 4,8"""
        # goods:4210:Founding Rain of Stars
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4210, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4210, CompareType.GreaterOrEqual, 1, True)):
            """State 9,10"""
            # goods:4220:Stars of Ruin
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4220, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4220, CompareType.GreaterOrEqual, 1, True)):
                """State 11,16"""
                return 0
            else:
                pass
        else:
            """State 14"""
            Label('L0')
            # goods:4220:Stars of Ruin
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4220, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4220, CompareType.GreaterOrEqual, 1, True)):
                """State 13"""
                pass
            else:
                """State 15"""
                Label('L1')
                """State 19"""
                return 3
    # goods:4210:Founding Rain of Stars
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4210, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4210, CompareType.GreaterOrEqual, 1, True)):
        """State 6"""
        Goto('L0')
    # goods:4220:Stars of Ruin
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4220, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4220, CompareType.GreaterOrEqual, 1, True)):
        """State 7"""
        Goto('L1')
    """State 12,18"""
    return 2
    """State 3"""
    Label('L2')
    """State 17"""
    return 1

def t420006100_x51():
    """State 0,1"""
    # goods:4200:Comet Azur
    # goods:4210:Founding Rain of Stars
    # goods:4220:Stars of Ruin
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4200, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4210, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4220, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4200, CompareType.GreaterOrEqual, 1, True) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4210, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
        4220, CompareType.GreaterOrEqual, 1, True)):
        """State 2,4"""
        return 0
    else:
        """State 3,5"""
        return 1

def t420006100_x52():
    """State 0,1"""
    # goods:4200:Comet Azur
    # goods:4210:Founding Rain of Stars
    # goods:4220:Stars of Ruin
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4200, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4210, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4220, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4200, CompareType.GreaterOrEqual, 1, True) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4210, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
        4220, CompareType.GreaterOrEqual, 1, True)):
        pass
    else:
        Goto('L2')
    """State 2,5"""
    # goods:4200:Comet Azur
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4200, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4200, CompareType.GreaterOrEqual, 1, True)):
        """State 4,8"""
        # goods:4210:Founding Rain of Stars
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4210, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4210, CompareType.GreaterOrEqual, 1, True)):
            """State 9"""
            pass
        else:
            """State 11"""
            Label('L0')
            # goods:4220:Stars of Ruin
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4220, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4220, CompareType.GreaterOrEqual, 1, True)):
                """State 10"""
                pass
            else:
                """State 12"""
                Label('L1')
                """State 15"""
                return 2
    # goods:4210:Founding Rain of Stars
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4210, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4210, CompareType.GreaterOrEqual, 1, True)):
        """State 6"""
        Goto('L0')
    # goods:4220:Stars of Ruin
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4220, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4220, CompareType.GreaterOrEqual, 1, True)):
        """State 7"""
        Goto('L1')
    """State 13"""
    return 0
    """State 3"""
    Label('L2')
    """State 14"""
    return 1

def t420006100_x53():
    """State 0,1"""
    # goods:4300:Glintblade Phalanx
    # goods:4301:Carian Phalanx
    # goods:4302:Greatblade Phalanx
    # goods:4360:Rennala's Full Moon
    # goods:4361:Ranni's Dark Moon
    # goods:4370:Magic Downpour
    # goods:4380:Loretta's Greatbow
    # goods:4381:Loretta's Mastery
    # goods:4390:Magic Glintblade
    # goods:4430:Carian Greatsword
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4300, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4301, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4302, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, False) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4370, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual, 1, False) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4430, CompareType.GreaterOrEqual, 1, False)):
        pass
    else:
        """State 8"""
        # goods:4431:Adula's Moonblade
        # goods:4440:Carian Slicer
        # goods:4450:Carian Piercer
        # goods:4480:Lucidity
        # goods:4640:Carian Retaliation
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4431, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4440, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual,
            1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4480, CompareType.GreaterOrEqual, 1, False)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4640, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4431, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4440, CompareType.GreaterOrEqual,
            1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4480, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            4640, CompareType.GreaterOrEqual, 1, True)):
            pass
        else:
            """State 65"""
            # goods:4300:Glintblade Phalanx
            # goods:4301:Carian Phalanx
            # goods:4302:Greatblade Phalanx
            # goods:4360:Rennala's Full Moon
            # goods:4361:Ranni's Dark Moon
            # goods:4370:Magic Downpour
            # goods:4380:Loretta's Greatbow
            # goods:4381:Loretta's Mastery
            # goods:4390:Magic Glintblade
            # goods:4430:Carian Greatsword
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4300, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
                4301, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4302,
                CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual,
                1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, True)
                or ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
                4380, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4381,
                CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual,
                1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual, 1, True)):
                pass
            else:
                """State 9,67"""
                return 1
    """State 7,10"""
    # goods:4300:Glintblade Phalanx
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4300, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4300, CompareType.GreaterOrEqual, 1, True)):
        """State 2,3"""
        # goods:4301:Carian Phalanx
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4301, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4301, CompareType.GreaterOrEqual, 1, True)):
            """State 4,5"""
            # goods:4302:Greatblade Phalanx
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4302, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4302, CompareType.GreaterOrEqual, 1, True)):
                pass
            else:
                """State 51"""
                Label('L0')
                # goods:4360:Rennala's Full Moon
                if (ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, True)):
                    pass
                else:
                    """State 52"""
                    Label('L1')
                    # goods:4361:Ranni's Dark Moon
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, True)):
                        pass
                    else:
                        """State 53"""
                        Label('L2')
                        # goods:4370:Magic Downpour
                        assert (ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual,
                                1, True))
        else:
            """State 26"""
            Label('L3')
            # goods:4302:Greatblade Phalanx
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4302, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4302, CompareType.GreaterOrEqual, 1, True)):
                """State 25"""
                Goto('L0')
            else:
                """State 27"""
                Label('L4')
                # goods:4360:Rennala's Full Moon
                if (ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, True)):
                    """State 31"""
                    Goto('L1')
                else:
                    """State 28"""
                    Label('L5')
                    # goods:4361:Ranni's Dark Moon
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, True)):
                        """State 32"""
                        Goto('L2')
                    else:
                        """State 29"""
                        Label('L6')
                        # goods:4370:Magic Downpour
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual, 1, False)
                            or ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual, 1,
                            True)):
                            """State 33,54"""
                            # goods:4380:Loretta's Greatbow
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual,
                                1, True)):
                                pass
                            else:
                                """State 55"""
                                Label('L7')
                                # goods:4381:Loretta's Mastery
                                if (ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual,
                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual,
                                    1, True)):
                                    pass
                                else:
                                    """State 56"""
                                    Label('L8')
                                    # goods:4390:Magic Glintblade
                                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual,
                                        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual,
                                        1, True)):
                                        pass
                                    else:
                                        """State 57"""
                                        Label('L9')
                                        # goods:4430:Carian Greatsword
                                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual,
                                            1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual,
                                            1, True)):
                                            pass
                                        else:
                                            """State 58"""
                                            Label('L10')
                                            # goods:4431:Adula's Moonblade
                                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4431, CompareType.GreaterOrEqual,
                                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4431,
                                                CompareType.GreaterOrEqual, 1, True)):
                                                pass
                                            else:
                                                """State 59"""
                                                Label('L11')
                                                # goods:4440:Carian Slicer
                                                if (ComparePlayerInventoryNumber(ItemType.Goods, 4440, CompareType.GreaterOrEqual,
                                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4440,
                                                    CompareType.GreaterOrEqual, 1, True)):
                                                    pass
                                                else:
                                                    """State 60"""
                                                    Label('L12')
                                                    # goods:4450:Carian Piercer
                                                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual,
                                                        1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                        4450, CompareType.GreaterOrEqual, 1, True)):
                                                        pass
                                                    else:
                                                        """State 61"""
                                                        Label('L13')
                                                        # goods:4480:Lucidity
                                                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4480,
                                                            CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                            4480, CompareType.GreaterOrEqual, 1, True)):
                                                            pass
                                                        else:
                                                            """State 62"""
                                                            Label('L14')
                                                            # goods:4640:Carian Retaliation
                                                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4640,
                                                                CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                4640, CompareType.GreaterOrEqual, 1, True)):
                                                                pass
                                                            else:
                                                                """State 63"""
                                                                Label('L15')
                                                                """State 68"""
                                                                return 2
                        else:
                            """State 30"""
                            Label('L16')
                            # goods:4380:Loretta's Greatbow
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual,
                                1, True)):
                                """State 34"""
                                Goto('L7')
                            else:
                                """State 35"""
                                Label('L17')
                                # goods:4381:Loretta's Mastery
                                if (ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual,
                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual,
                                    1, True)):
                                    """State 36"""
                                    Goto('L8')
                                else:
                                    """State 37"""
                                    Label('L18')
                                    # goods:4390:Magic Glintblade
                                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual,
                                        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual,
                                        1, True)):
                                        """State 38"""
                                        Goto('L9')
                                    else:
                                        """State 39"""
                                        Label('L19')
                                        # goods:4430:Carian Greatsword
                                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual,
                                            1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual,
                                            1, True)):
                                            """State 40"""
                                            Goto('L10')
                                        else:
                                            """State 41"""
                                            Label('L20')
                                            # goods:4431:Adula's Moonblade
                                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4431, CompareType.GreaterOrEqual,
                                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4431,
                                                CompareType.GreaterOrEqual, 1, True)):
                                                """State 46"""
                                                Goto('L11')
                                            else:
                                                """State 42"""
                                                Label('L21')
                                                # goods:4440:Carian Slicer
                                                if (ComparePlayerInventoryNumber(ItemType.Goods, 4440, CompareType.GreaterOrEqual,
                                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4440,
                                                    CompareType.GreaterOrEqual, 1, True)):
                                                    """State 47"""
                                                    Goto('L12')
                                                else:
                                                    """State 43"""
                                                    Label('L22')
                                                    # goods:4450:Carian Piercer
                                                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual,
                                                        1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                        4450, CompareType.GreaterOrEqual, 1, True)):
                                                        """State 48"""
                                                        Goto('L13')
                                                    else:
                                                        """State 44"""
                                                        Label('L23')
                                                        # goods:4480:Lucidity
                                                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4480,
                                                            CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                            4480, CompareType.GreaterOrEqual, 1, True)):
                                                            """State 49"""
                                                            Goto('L14')
                                                        else:
                                                            """State 45"""
                                                            Label('L24')
                                                            # goods:4640:Carian Retaliation
                                                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4640,
                                                                CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                4640, CompareType.GreaterOrEqual, 1, True)):
                                                                """State 50"""
                                                                Goto('L15')
                                                            else:
                                                                """State 64"""
                                                                Label('L25')
                                                                """State 69"""
                                                                return 3
    # goods:4301:Carian Phalanx
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4301, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4301, CompareType.GreaterOrEqual, 1, True)):
        """State 11"""
        Goto('L3')
    # goods:4302:Greatblade Phalanx
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4302, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4302, CompareType.GreaterOrEqual, 1, True)):
        """State 12"""
        Goto('L4')
    # goods:4360:Rennala's Full Moon
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4360, CompareType.GreaterOrEqual, 1, True)):
        """State 13"""
        Goto('L5')
    # goods:4361:Ranni's Dark Moon
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4361, CompareType.GreaterOrEqual, 1, True)):
        """State 14"""
        Goto('L6')
    # goods:4370:Magic Downpour
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4370, CompareType.GreaterOrEqual, 1, True)):
        """State 15"""
        Goto('L16')
    # goods:4380:Loretta's Greatbow
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4380, CompareType.GreaterOrEqual, 1, True)):
        """State 16"""
        Goto('L17')
    # goods:4381:Loretta's Mastery
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4381, CompareType.GreaterOrEqual, 1, True)):
        """State 17"""
        Goto('L18')
    # goods:4390:Magic Glintblade
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4390, CompareType.GreaterOrEqual, 1, True)):
        """State 18"""
        Goto('L19')
    # goods:4430:Carian Greatsword
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4430, CompareType.GreaterOrEqual, 1, True)):
        """State 19"""
        Goto('L20')
    # goods:4431:Adula's Moonblade
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4431, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4431, CompareType.GreaterOrEqual, 1, True)):
        """State 20"""
        Goto('L21')
    # goods:4440:Carian Slicer
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4440, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4440, CompareType.GreaterOrEqual, 1, True)):
        """State 21"""
        Goto('L22')
    # goods:4450:Carian Piercer
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4450, CompareType.GreaterOrEqual, 1, True)):
        """State 22"""
        Goto('L23')
    # goods:4480:Lucidity
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4480, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4480, CompareType.GreaterOrEqual, 1, True)):
        """State 23"""
        Goto('L24')
    # goods:4640:Carian Retaliation
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4640, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4640, CompareType.GreaterOrEqual, 1, True)):
        """State 24"""
        Goto('L25')
    """State 6,66"""
    return 0

def t420006100_x54():
    """State 0,1"""
    # goods:4300:Glintblade Phalanx
    # goods:4301:Carian Phalanx
    # goods:4302:Greatblade Phalanx
    # goods:4360:Rennala's Full Moon
    # goods:4361:Ranni's Dark Moon
    # goods:4370:Magic Downpour
    # goods:4380:Loretta's Greatbow
    # goods:4381:Loretta's Mastery
    # goods:4390:Magic Glintblade
    # goods:4430:Carian Greatsword
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4300, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4301, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4302, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, False) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4370, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual, 1, False) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4430, CompareType.GreaterOrEqual, 1, False)):
        pass
    else:
        """State 3"""
        # goods:4431:Adula's Moonblade
        # goods:4440:Carian Slicer
        # goods:4450:Carian Piercer
        # goods:4480:Lucidity
        # goods:4640:Carian Retaliation
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4431, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4440, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual,
            1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4480, CompareType.GreaterOrEqual, 1, False)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4640, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4431, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4440, CompareType.GreaterOrEqual,
            1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4480, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            4640, CompareType.GreaterOrEqual, 1, True)):
            pass
        else:
            """State 5"""
            # goods:4300:Glintblade Phalanx
            # goods:4301:Carian Phalanx
            # goods:4302:Greatblade Phalanx
            # goods:4360:Rennala's Full Moon
            # goods:4361:Ranni's Dark Moon
            # goods:4370:Magic Downpour
            # goods:4380:Loretta's Greatbow
            # goods:4381:Loretta's Mastery
            # goods:4390:Magic Glintblade
            # goods:4430:Carian Greatsword
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4300, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
                4301, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4302,
                CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual,
                1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, True)
                or ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
                4380, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4381,
                CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual,
                1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual, 1, True)):
                pass
            else:
                """State 4,7"""
                return 1
    """State 2,6"""
    return 0

def t420006100_x55():
    """State 0,1"""
    # goods:4300:Glintblade Phalanx
    # goods:4301:Carian Phalanx
    # goods:4302:Greatblade Phalanx
    # goods:4360:Rennala's Full Moon
    # goods:4361:Ranni's Dark Moon
    # goods:4370:Magic Downpour
    # goods:4380:Loretta's Greatbow
    # goods:4381:Loretta's Mastery
    # goods:4390:Magic Glintblade
    # goods:4430:Carian Greatsword
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4300, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4301, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4302, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, False) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4370, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual, 1, False) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4430, CompareType.GreaterOrEqual, 1, False)):
        pass
    else:
        """State 6"""
        # goods:4431:Adula's Moonblade
        # goods:4440:Carian Slicer
        # goods:4450:Carian Piercer
        # goods:4480:Lucidity
        # goods:4640:Carian Retaliation
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4431, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4440, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual,
            1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4480, CompareType.GreaterOrEqual, 1, False)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4640, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4431, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4440, CompareType.GreaterOrEqual,
            1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4480, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            4640, CompareType.GreaterOrEqual, 1, True)):
            pass
        else:
            """State 50"""
            # goods:4300:Glintblade Phalanx
            # goods:4301:Carian Phalanx
            # goods:4302:Greatblade Phalanx
            # goods:4360:Rennala's Full Moon
            # goods:4361:Ranni's Dark Moon
            # goods:4370:Magic Downpour
            # goods:4380:Loretta's Greatbow
            # goods:4381:Loretta's Mastery
            # goods:4390:Magic Glintblade
            # goods:4430:Carian Greatsword
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4300, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
                4301, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4302,
                CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual,
                1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, True)
                or ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
                4380, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4381,
                CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual,
                1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual, 1, True)):
                pass
            else:
                """State 7,52"""
                return 1
    """State 5,8"""
    # goods:4300:Glintblade Phalanx
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4300, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4300, CompareType.GreaterOrEqual, 1, True)):
        """State 2,3"""
        # goods:4301:Carian Phalanx
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4301, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4301, CompareType.GreaterOrEqual, 1, True)):
            """State 4"""
            pass
        else:
            """State 24"""
            Label('L0')
            # goods:4302:Greatblade Phalanx
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4302, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4302, CompareType.GreaterOrEqual, 1, True)):
                """State 23"""
                pass
            else:
                """State 25"""
                Label('L1')
                # goods:4360:Rennala's Full Moon
                if (ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, True)):
                    """State 29"""
                    pass
                else:
                    """State 26"""
                    Label('L2')
                    # goods:4361:Ranni's Dark Moon
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, True)):
                        """State 30"""
                        pass
                    else:
                        """State 27"""
                        Label('L3')
                        # goods:4370:Magic Downpour
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual, 1, False)
                            or ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual, 1,
                            True)):
                            """State 31"""
                            pass
                        else:
                            """State 28"""
                            Label('L4')
                            # goods:4380:Loretta's Greatbow
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual,
                                1, True)):
                                """State 32"""
                                pass
                            else:
                                """State 33"""
                                Label('L5')
                                # goods:4381:Loretta's Mastery
                                if (ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual,
                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual,
                                    1, True)):
                                    """State 34"""
                                    pass
                                else:
                                    """State 35"""
                                    Label('L6')
                                    # goods:4390:Magic Glintblade
                                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual,
                                        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual,
                                        1, True)):
                                        """State 36"""
                                        pass
                                    else:
                                        """State 37"""
                                        Label('L7')
                                        # goods:4430:Carian Greatsword
                                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual,
                                            1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual,
                                            1, True)):
                                            """State 38"""
                                            pass
                                        else:
                                            """State 39"""
                                            Label('L8')
                                            # goods:4431:Adula's Moonblade
                                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4431, CompareType.GreaterOrEqual,
                                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4431,
                                                CompareType.GreaterOrEqual, 1, True)):
                                                """State 44"""
                                                pass
                                            else:
                                                """State 40"""
                                                Label('L9')
                                                # goods:4440:Carian Slicer
                                                if (ComparePlayerInventoryNumber(ItemType.Goods, 4440, CompareType.GreaterOrEqual,
                                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4440,
                                                    CompareType.GreaterOrEqual, 1, True)):
                                                    """State 45"""
                                                    pass
                                                else:
                                                    """State 41"""
                                                    Label('L10')
                                                    # goods:4450:Carian Piercer
                                                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual,
                                                        1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                        4450, CompareType.GreaterOrEqual, 1, True)):
                                                        """State 46"""
                                                        pass
                                                    else:
                                                        """State 42"""
                                                        Label('L11')
                                                        # goods:4480:Lucidity
                                                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4480,
                                                            CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                            4480, CompareType.GreaterOrEqual, 1, True)):
                                                            """State 47"""
                                                            pass
                                                        else:
                                                            """State 43"""
                                                            Label('L12')
                                                            # goods:4640:Carian Retaliation
                                                            if (ComparePlayerInventoryNumber(ItemType.Goods, 4640,
                                                                CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                                                                4640, CompareType.GreaterOrEqual, 1, True)):
                                                                """State 48"""
                                                                pass
                                                            else:
                                                                """State 49"""
                                                                Label('L13')
                                                                """State 53"""
                                                                return 2
    # goods:4301:Carian Phalanx
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4301, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4301, CompareType.GreaterOrEqual, 1, True)):
        """State 9"""
        Goto('L0')
    # goods:4302:Greatblade Phalanx
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4302, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4302, CompareType.GreaterOrEqual, 1, True)):
        """State 10"""
        Goto('L1')
    # goods:4360:Rennala's Full Moon
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4360, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4360, CompareType.GreaterOrEqual, 1, True)):
        """State 11"""
        Goto('L2')
    # goods:4361:Ranni's Dark Moon
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4361, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4361, CompareType.GreaterOrEqual, 1, True)):
        """State 12"""
        Goto('L3')
    # goods:4370:Magic Downpour
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4370, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4370, CompareType.GreaterOrEqual, 1, True)):
        """State 13"""
        Goto('L4')
    # goods:4380:Loretta's Greatbow
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4380, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4380, CompareType.GreaterOrEqual, 1, True)):
        """State 14"""
        Goto('L5')
    # goods:4381:Loretta's Mastery
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4381, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4381, CompareType.GreaterOrEqual, 1, True)):
        """State 15"""
        Goto('L6')
    # goods:4390:Magic Glintblade
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4390, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4390, CompareType.GreaterOrEqual, 1, True)):
        """State 16"""
        Goto('L7')
    # goods:4430:Carian Greatsword
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4430, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4430, CompareType.GreaterOrEqual, 1, True)):
        """State 17"""
        Goto('L8')
    # goods:4431:Adula's Moonblade
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4431, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4431, CompareType.GreaterOrEqual, 1, True)):
        """State 18"""
        Goto('L9')
    # goods:4440:Carian Slicer
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4440, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4440, CompareType.GreaterOrEqual, 1, True)):
        """State 19"""
        Goto('L10')
    # goods:4450:Carian Piercer
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4450, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4450, CompareType.GreaterOrEqual, 1, True)):
        """State 20"""
        Goto('L11')
    # goods:4480:Lucidity
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4480, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4480, CompareType.GreaterOrEqual, 1, True)):
        """State 21"""
        Goto('L12')
    # goods:4640:Carian Retaliation
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4640, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4640, CompareType.GreaterOrEqual, 1, True)):
        """State 22"""
        Goto('L13')
    """State 51"""
    return 0

def t420006100_x56():
    """State 0,1"""
    # goods:4500:Shattering Crystal
    # goods:4510:Crystal Release
    # goods:4520:Crystal Torrent
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4500, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4520, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4500, CompareType.GreaterOrEqual, 1, True) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4510, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
        4520, CompareType.GreaterOrEqual, 1, True)):
        pass
    else:
        Goto('L2')
    """State 2,5"""
    # goods:4500:Shattering Crystal
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4500, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4500, CompareType.GreaterOrEqual, 1, True)):
        """State 4,8"""
        # goods:4510:Crystal Release
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4510, CompareType.GreaterOrEqual, 1, True)):
            """State 9,10"""
            # goods:4520:Crystal Torrent
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4520, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4520, CompareType.GreaterOrEqual, 1, True)):
                """State 11,16"""
                return 0
            else:
                pass
        else:
            """State 14"""
            Label('L0')
            # goods:4520:Crystal Torrent
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4520, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4520, CompareType.GreaterOrEqual, 1, True)):
                """State 13"""
                pass
            else:
                """State 15"""
                Label('L1')
                """State 19"""
                return 3
    # goods:4510:Crystal Release
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4510, CompareType.GreaterOrEqual, 1, True)):
        """State 6"""
        Goto('L0')
    # goods:4520:Crystal Torrent
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4520, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4520, CompareType.GreaterOrEqual, 1, True)):
        """State 7"""
        Goto('L1')
    """State 12,18"""
    return 2
    """State 3"""
    Label('L2')
    """State 17"""
    return 1

def t420006100_x57():
    """State 0,1"""
    # goods:4500:Shattering Crystal
    # goods:4510:Crystal Release
    # goods:4520:Crystal Torrent
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4500, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4520, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4500, CompareType.GreaterOrEqual, 1, True) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4510, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
        4520, CompareType.GreaterOrEqual, 1, True)):
        """State 2,4"""
        return 0
    else:
        """State 3,5"""
        return 1

def t420006100_x58():
    """State 0,1"""
    # goods:4500:Shattering Crystal
    # goods:4510:Crystal Release
    # goods:4520:Crystal Torrent
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4500, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4520, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4500, CompareType.GreaterOrEqual, 1, True) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4510, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
        4520, CompareType.GreaterOrEqual, 1, True)):
        pass
    else:
        Goto('L2')
    """State 2,5"""
    # goods:4500:Shattering Crystal
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4500, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4500, CompareType.GreaterOrEqual, 1, True)):
        """State 4,8"""
        # goods:4510:Crystal Release
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4510, CompareType.GreaterOrEqual, 1, True)):
            """State 9"""
            pass
        else:
            """State 11"""
            Label('L0')
            # goods:4520:Crystal Torrent
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4520, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4520, CompareType.GreaterOrEqual, 1, True)):
                """State 10"""
                pass
            else:
                """State 12"""
                Label('L1')
                """State 15"""
                return 2
    # goods:4510:Crystal Release
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4510, CompareType.GreaterOrEqual, 1, True)):
        """State 6"""
        Goto('L0')
    # goods:4520:Crystal Torrent
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4520, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4520, CompareType.GreaterOrEqual, 1, True)):
        """State 7"""
        Goto('L1')
    """State 13"""
    return 0
    """State 3"""
    Label('L2')
    """State 14"""
    return 1

def t420006100_x59():
    """State 0,1"""
    # goods:4600:Ambush Shard
    # goods:4610:Night Shard
    # goods:4620:Night Comet
    # goods:4650:Eternal Darkness
    # goods:4660:Unseen Blade
    # goods:4670:Unseen Form
    # goods:6500:Night Maiden's Mist
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4600, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4610, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, False) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4670, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
        1, False)):
        pass
    else:
        """State 32"""
        # goods:4600:Ambush Shard
        # goods:4610:Night Shard
        # goods:4620:Night Comet
        # goods:4650:Eternal Darkness
        # goods:4660:Unseen Blade
        # goods:4670:Unseen Form
        # goods:6500:Night Maiden's Mist
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4600, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            4610, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual,
            1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            4670, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
            1, True)):
            pass
        else:
            """State 3,34"""
            return 1
    """State 2,5"""
    # goods:4600:Ambush Shard
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4600, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4600, CompareType.GreaterOrEqual, 1, True)):
        """State 4,8"""
        # goods:4610:Night Shard
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4610, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4610, CompareType.GreaterOrEqual, 1, True)):
            """State 9,10"""
            # goods:4620:Night Comet
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4620, CompareType.GreaterOrEqual, 1, True)):
                pass
            else:
                """State 28"""
                Label('L0')
                # goods:4650:Eternal Darkness
                if (ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, True)):
                    pass
                else:
                    """State 29"""
                    Label('L1')
                    # goods:4660:Unseen Blade
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, True)):
                        pass
                    else:
                        """State 30"""
                        Label('L2')
                        # goods:4670:Unseen Form
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4670, CompareType.GreaterOrEqual, 1, False)
                            or ComparePlayerInventoryNumber(ItemType.Goods, 4670, CompareType.GreaterOrEqual, 1,
                            True)):
                            pass
                        else:
                            """State 31"""
                            Label('L3')
                            # goods:6500:Night Maiden's Mist
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
                                1, True)):
                                pass
                            else:
                                """State 12"""
                                Label('L4')
                                """State 35"""
                                return 2
        else:
            """State 14"""
            Label('L5')
            # goods:4620:Night Comet
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4620, CompareType.GreaterOrEqual, 1, True)):
                """State 13"""
                Goto('L0')
            else:
                """State 20"""
                Label('L6')
                # goods:4650:Eternal Darkness
                if (ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, True)):
                    """State 24"""
                    Goto('L1')
                else:
                    """State 21"""
                    Label('L7')
                    # goods:4660:Unseen Blade
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, True)):
                        """State 25"""
                        Goto('L2')
                    else:
                        """State 22"""
                        Label('L8')
                        # goods:4670:Unseen Form
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4670, CompareType.GreaterOrEqual, 1, False)
                            or ComparePlayerInventoryNumber(ItemType.Goods, 4670, CompareType.GreaterOrEqual, 1,
                            True)):
                            """State 26"""
                            Goto('L3')
                        else:
                            """State 23"""
                            Label('L9')
                            # goods:6500:Night Maiden's Mist
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
                                1, True)):
                                """State 27"""
                                Goto('L4')
                            else:
                                """State 15"""
                                Label('L10')
                                """State 36"""
                                return 3
    # goods:4610:Night Shard
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4610, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4610, CompareType.GreaterOrEqual, 1, True)):
        """State 6"""
        Goto('L5')
    # goods:4620:Night Comet
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4620, CompareType.GreaterOrEqual, 1, True)):
        """State 7"""
        Goto('L6')
    # goods:4650:Eternal Darkness
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4650, CompareType.GreaterOrEqual, 1, True)):
        """State 16"""
        Goto('L7')
    # goods:4660:Unseen Blade
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4660, CompareType.GreaterOrEqual, 1, True)):
        """State 17"""
        Goto('L8')
    # goods:4670:Unseen Form
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4670, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4670, CompareType.GreaterOrEqual, 1, True)):
        """State 18"""
        Goto('L9')
    # goods:6500:Night Maiden's Mist
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          6500, CompareType.GreaterOrEqual, 1, True)):
        """State 19"""
        Goto('L10')
    """State 11,33"""
    return 0

def t420006100_x60():
    """State 0,1"""
    # goods:4600:Ambush Shard
    # goods:4610:Night Shard
    # goods:4620:Night Comet
    # goods:4650:Eternal Darkness
    # goods:4660:Unseen Blade
    # goods:4670:Unseen Form
    # goods:6500:Night Maiden's Mist
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4600, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4610, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, False) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4670, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
        1, False)):
        pass
    else:
        """State 4"""
        # goods:4600:Ambush Shard
        # goods:4610:Night Shard
        # goods:4620:Night Comet
        # goods:4650:Eternal Darkness
        # goods:4660:Unseen Blade
        # goods:4670:Unseen Form
        # goods:6500:Night Maiden's Mist
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4600, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            4610, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual,
            1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            4670, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
            1, True)):
            pass
        else:
            """State 3,6"""
            return 1
    """State 2,5"""
    return 0

def t420006100_x61():
    """State 0,1"""
    # goods:4600:Ambush Shard
    # goods:4610:Night Shard
    # goods:4620:Night Comet
    # goods:4650:Eternal Darkness
    # goods:4660:Unseen Blade
    # goods:4670:Unseen Form
    # goods:6500:Night Maiden's Mist
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4600, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4610, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, False) or
        ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4670, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
        1, False)):
        pass
    else:
        """State 25"""
        # goods:4600:Ambush Shard
        # goods:4610:Night Shard
        # goods:4620:Night Comet
        # goods:4650:Eternal Darkness
        # goods:4660:Unseen Blade
        # goods:4670:Unseen Form
        # goods:6500:Night Maiden's Mist
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4600, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            4610, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual,
            1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            4670, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
            1, True)):
            pass
        else:
            """State 3,27"""
            return 1
    """State 2,5"""
    # goods:4600:Ambush Shard
    if (ComparePlayerInventoryNumber(ItemType.Goods, 4600, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        4600, CompareType.GreaterOrEqual, 1, True)):
        """State 4,8"""
        # goods:4610:Night Shard
        if (ComparePlayerInventoryNumber(ItemType.Goods, 4610, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            4610, CompareType.GreaterOrEqual, 1, True)):
            """State 9"""
            pass
        else:
            """State 11"""
            Label('L0')
            # goods:4620:Night Comet
            if (ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
                4620, CompareType.GreaterOrEqual, 1, True)):
                """State 10"""
                pass
            else:
                """State 17"""
                Label('L1')
                # goods:4650:Eternal Darkness
                if (ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, False) or
                    ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, True)):
                    """State 21"""
                    pass
                else:
                    """State 18"""
                    Label('L2')
                    # goods:4660:Unseen Blade
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, True)):
                        """State 22"""
                        pass
                    else:
                        """State 19"""
                        Label('L3')
                        # goods:4670:Unseen Form
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 4670, CompareType.GreaterOrEqual, 1, False)
                            or ComparePlayerInventoryNumber(ItemType.Goods, 4670, CompareType.GreaterOrEqual, 1,
                            True)):
                            """State 23"""
                            pass
                        else:
                            """State 20"""
                            Label('L4')
                            # goods:6500:Night Maiden's Mist
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual,
                                1, True)):
                                """State 24"""
                                pass
                            else:
                                """State 12"""
                                Label('L5')
                                """State 28"""
                                return 2
    # goods:4610:Night Shard
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4610, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4610, CompareType.GreaterOrEqual, 1, True)):
        """State 6"""
        Goto('L0')
    # goods:4620:Night Comet
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4620, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4620, CompareType.GreaterOrEqual, 1, True)):
        """State 7"""
        Goto('L1')
    # goods:4650:Eternal Darkness
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4650, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4650, CompareType.GreaterOrEqual, 1, True)):
        """State 13"""
        Goto('L2')
    # goods:4660:Unseen Blade
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4660, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4660, CompareType.GreaterOrEqual, 1, True)):
        """State 14"""
        Goto('L3')
    # goods:4670:Unseen Form
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 4670, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          4670, CompareType.GreaterOrEqual, 1, True)):
        """State 15"""
        Goto('L4')
    # goods:6500:Night Maiden's Mist
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 6500, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          6500, CompareType.GreaterOrEqual, 1, True)):
        """State 16"""
        Goto('L5')
    """State 26"""
    return 0

def t420006100_x62():
    """State 0,1"""
    # goods:2004300:Miriam's Vanishing
    # goods:2004310:Glintblade Trio
    # goods:2004320:Rellana's Twin Moons
    # goods:2004500:Glintstone Nail
    # goods:2004510:Glintstone Nails
    # goods:2007410:Fleeting Microcosm
    # goods:2007420:Cherishing Fingers
    if (ComparePlayerInventoryNumber(ItemType.Goods, 2004300, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        2004310, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004320,
        CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, False)
        or ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        2007410, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2007420,
        CompareType.GreaterOrEqual, 1, False)):
        pass
    else:
        """State 36"""
        # goods:2004300:Miriam's Vanishing
        # goods:2004310:Glintblade Trio
        # goods:2004320:Rellana's Twin Moons
        # goods:2004500:Glintstone Nail
        # goods:2004510:Glintstone Nails
        # goods:2007410:Fleeting Microcosm
        # goods:2007420:Cherishing Fingers
        if (ComparePlayerInventoryNumber(ItemType.Goods, 2004300, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            2004310, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2004320,
            CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual,
            1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            2007410, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2007420,
            CompareType.GreaterOrEqual, 1, True)):
            pass
        else:
            """State 3,38"""
            return 1
    """State 2,5"""
    # goods:2004300:Miriam's Vanishing
    if (ComparePlayerInventoryNumber(ItemType.Goods, 2004300, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        2004300, CompareType.GreaterOrEqual, 1, True)):
        """State 4,8"""
        # goods:2004310:Glintblade Trio
        if (ComparePlayerInventoryNumber(ItemType.Goods, 2004310, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            2004310, CompareType.GreaterOrEqual, 1, True)):
            """State 9,10"""
            # goods:2004320:Rellana's Twin Moons
            if (ComparePlayerInventoryNumber(ItemType.Goods, 2004320, CompareType.GreaterOrEqual, 1, False) or
                ComparePlayerInventoryNumber(ItemType.Goods, 2004320, CompareType.GreaterOrEqual, 1, True)):
                pass
            else:
                """State 28"""
                Label('L0')
                if (ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual, 1, False)
                    or ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual, 1, True)):
                    pass
                else:
                    """State 29"""
                    Label('L1')
                    # goods:2004500:Glintstone Nail
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1,
                        True)):
                        pass
                    else:
                        """State 30"""
                        Label('L2')
                        # goods:2004510:Glintstone Nails
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1,
                            False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual,
                            1, True)):
                            pass
                        else:
                            """State 31"""
                            Label('L3')
                            # goods:2007410:Fleeting Microcosm
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 2007410, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2007410, CompareType.GreaterOrEqual,
                                1, True)):
                                pass
                            else:
                                """State 35"""
                                Label('L4')
                                # goods:2007420:Cherishing Fingers
                                if (ComparePlayerInventoryNumber(ItemType.Goods, 2007420, CompareType.GreaterOrEqual,
                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2007420, CompareType.GreaterOrEqual,
                                    1, True)):
                                    pass
                                else:
                                    """State 12"""
                                    Label('L5')
                                    """State 39"""
                                    return 2
        else:
            """State 14"""
            Label('L6')
            # goods:2004320:Rellana's Twin Moons
            if (ComparePlayerInventoryNumber(ItemType.Goods, 2004320, CompareType.GreaterOrEqual, 1, False) or
                ComparePlayerInventoryNumber(ItemType.Goods, 2004320, CompareType.GreaterOrEqual, 1, True)):
                """State 13"""
                Goto('L0')
            else:
                """State 20"""
                Label('L7')
                if (ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual, 1, False)
                    or ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual, 1, True)):
                    """State 24"""
                    Goto('L1')
                else:
                    """State 21"""
                    Label('L8')
                    # goods:2004500:Glintstone Nail
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1,
                        True)):
                        """State 25"""
                        Goto('L2')
                    else:
                        """State 22"""
                        Label('L9')
                        # goods:2004510:Glintstone Nails
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1,
                            False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual,
                            1, True)):
                            """State 26"""
                            Goto('L3')
                        else:
                            """State 23"""
                            Label('L10')
                            # goods:2007410:Fleeting Microcosm
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 2007410, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2007410, CompareType.GreaterOrEqual,
                                1, True)):
                                """State 27"""
                                Goto('L4')
                            else:
                                """State 33"""
                                Label('L11')
                                # goods:2007420:Cherishing Fingers
                                if (ComparePlayerInventoryNumber(ItemType.Goods, 2007420, CompareType.GreaterOrEqual,
                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2007420, CompareType.GreaterOrEqual,
                                    1, True)):
                                    """State 34"""
                                    Goto('L5')
                                else:
                                    """State 15"""
                                    Label('L12')
                                    """State 40"""
                                    return 3
    # goods:2004310:Glintblade Trio
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2004310, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2004310, CompareType.GreaterOrEqual, 1, True)):
        """State 6"""
        Goto('L6')
    # goods:2004320:Rellana's Twin Moons
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2004320, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2004320, CompareType.GreaterOrEqual, 1, True)):
        """State 7"""
        Goto('L7')
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2004330, CompareType.GreaterOrEqual, 1, True)):
        """State 16"""
        Goto('L8')
    # goods:2004500:Glintstone Nail
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2004500, CompareType.GreaterOrEqual, 1, True)):
        """State 17"""
        Goto('L9')
    # goods:2004510:Glintstone Nails
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2004510, CompareType.GreaterOrEqual, 1, True)):
        """State 18"""
        Goto('L10')
    # goods:2007410:Fleeting Microcosm
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2007410, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2007410, CompareType.GreaterOrEqual, 1, True)):
        """State 19"""
        Goto('L11')
    # goods:2007420:Cherishing Fingers
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2007420, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2007420, CompareType.GreaterOrEqual, 1, True)):
        """State 32"""
        Goto('L12')
    """State 11,37"""
    return 0

def t420006100_x63():
    """State 0,1"""
    # goods:2004300:Miriam's Vanishing
    # goods:2004310:Glintblade Trio
    # goods:2004320:Rellana's Twin Moons
    # goods:2004500:Glintstone Nail
    # goods:2004510:Glintstone Nails
    # goods:2007410:Fleeting Microcosm
    # goods:2007420:Cherishing Fingers
    if (ComparePlayerInventoryNumber(ItemType.Goods, 2004300, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        2004310, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004320,
        CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, False)
        or ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        2007410, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2007420,
        CompareType.GreaterOrEqual, 1, False)):
        pass
    else:
        """State 4"""
        # goods:2004300:Miriam's Vanishing
        # goods:2004310:Glintblade Trio
        # goods:2004320:Rellana's Twin Moons
        # goods:2004500:Glintstone Nail
        # goods:2004510:Glintstone Nails
        # goods:2007410:Fleeting Microcosm
        # goods:2007420:Cherishing Fingers
        if (ComparePlayerInventoryNumber(ItemType.Goods, 2004300, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            2004310, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2004320,
            CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual,
            1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            2007410, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2007420,
            CompareType.GreaterOrEqual, 1, True)):
            pass
        else:
            """State 3,6"""
            return 1
    """State 2,5"""
    return 0

def t420006100_x64():
    """State 0,1"""
    # goods:2004300:Miriam's Vanishing
    # goods:2004310:Glintblade Trio
    # goods:2004320:Rellana's Twin Moons
    # goods:2004500:Glintstone Nail
    # goods:2004510:Glintstone Nails
    # goods:2007410:Fleeting Microcosm
    # goods:2007420:Cherishing Fingers
    if (ComparePlayerInventoryNumber(ItemType.Goods, 2004300, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        2004310, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004320,
        CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, False)
        or ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        2007410, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2007420,
        CompareType.GreaterOrEqual, 1, False)):
        pass
    else:
        """State 28"""
        # goods:2004300:Miriam's Vanishing
        # goods:2004310:Glintblade Trio
        # goods:2004320:Rellana's Twin Moons
        # goods:2004500:Glintstone Nail
        # goods:2004510:Glintstone Nails
        # goods:2007410:Fleeting Microcosm
        # goods:2007420:Cherishing Fingers
        if (ComparePlayerInventoryNumber(ItemType.Goods, 2004300, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            2004310, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2004320,
            CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual,
            1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, True)
            or ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods,
            2007410, CompareType.GreaterOrEqual, 1, True) or ComparePlayerInventoryNumber(ItemType.Goods, 2007420,
            CompareType.GreaterOrEqual, 1, True)):
            pass
        else:
            """State 3,30"""
            return 1
    """State 2,5"""
    # goods:2004300:Miriam's Vanishing
    if (ComparePlayerInventoryNumber(ItemType.Goods, 2004300, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        2004300, CompareType.GreaterOrEqual, 1, True)):
        """State 4,8"""
        # goods:2004310:Glintblade Trio
        if (ComparePlayerInventoryNumber(ItemType.Goods, 2004310, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
            2004310, CompareType.GreaterOrEqual, 1, True)):
            """State 9"""
            pass
        else:
            """State 11"""
            Label('L0')
            # goods:2004320:Rellana's Twin Moons
            if (ComparePlayerInventoryNumber(ItemType.Goods, 2004320, CompareType.GreaterOrEqual, 1, False) or
                ComparePlayerInventoryNumber(ItemType.Goods, 2004320, CompareType.GreaterOrEqual, 1, True)):
                """State 10"""
                pass
            else:
                """State 17"""
                Label('L1')
                if (ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual, 1, False)
                    or ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual, 1, True)):
                    """State 21"""
                    pass
                else:
                    """State 18"""
                    Label('L2')
                    # goods:2004500:Glintstone Nail
                    if (ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, False)
                        or ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1,
                        True)):
                        """State 22"""
                        pass
                    else:
                        """State 19"""
                        Label('L3')
                        # goods:2004510:Glintstone Nails
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1,
                            False) or ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual,
                            1, True)):
                            """State 23"""
                            pass
                        else:
                            """State 20"""
                            Label('L4')
                            # goods:2007410:Fleeting Microcosm
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 2007410, CompareType.GreaterOrEqual,
                                1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2007410, CompareType.GreaterOrEqual,
                                1, True)):
                                """State 24"""
                                pass
                            else:
                                """State 26"""
                                Label('L5')
                                # goods:2007420:Cherishing Fingers
                                if (ComparePlayerInventoryNumber(ItemType.Goods, 2007420, CompareType.GreaterOrEqual,
                                    1, False) or ComparePlayerInventoryNumber(ItemType.Goods, 2007420, CompareType.GreaterOrEqual,
                                    1, True)):
                                    """State 27"""
                                    pass
                                else:
                                    """State 12"""
                                    Label('L6')
                                    """State 31"""
                                    return 2
    # goods:2004310:Glintblade Trio
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2004310, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2004310, CompareType.GreaterOrEqual, 1, True)):
        """State 6"""
        Goto('L0')
    # goods:2004320:Rellana's Twin Moons
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2004320, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2004320, CompareType.GreaterOrEqual, 1, True)):
        """State 7"""
        Goto('L1')
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2004330, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2004330, CompareType.GreaterOrEqual, 1, True)):
        """State 13"""
        Goto('L2')
    # goods:2004500:Glintstone Nail
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2004500, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2004500, CompareType.GreaterOrEqual, 1, True)):
        """State 14"""
        Goto('L3')
    # goods:2004510:Glintstone Nails
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2004510, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2004510, CompareType.GreaterOrEqual, 1, True)):
        """State 15"""
        Goto('L4')
    # goods:2007410:Fleeting Microcosm
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2007410, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2007410, CompareType.GreaterOrEqual, 1, True)):
        """State 16"""
        Goto('L5')
    # goods:2007420:Cherishing Fingers
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 2007420, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2007420, CompareType.GreaterOrEqual, 1, True)):
        """State 25"""
        Goto('L6')
    """State 29"""
    return 0

def t420006100_x65(goods1=_):
    """State 0,1"""
    if (ComparePlayerInventoryNumber(ItemType.Goods, goods1, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        goods1, CompareType.GreaterOrEqual, 1, True)):
        """State 2,4"""
        if not GetEventFlag(2051452735):
            """State 5,8"""
            SetEventFlag(2051452735, FlagState.On)
        elif not GetEventFlag(2051452736):
            """State 6,9"""
            SetEventFlag(2051452736, FlagState.On)
        else:
            """State 7,10"""
            SetEventFlag(2051452737, FlagState.On)
    else:
        """State 3"""
        pass
    """State 11"""
    return 0

def t420006100_x66():
    """State 0,2"""
    SetEventFlag(2051452735, FlagState.Off)
    """State 3"""
    SetEventFlag(2051452736, FlagState.Off)
    """State 4"""
    SetEventFlag(2051452737, FlagState.Off)
    """State 6"""
    # goods:4000:Glintstone Pebble
    assert t420006100_x65(goods1=4000)
    """State 7"""
    # goods:4001:Great Glintstone Shard
    assert t420006100_x65(goods1=4001)
    """State 8"""
    # goods:4010:Swift Glintstone Shard
    call = t420006100_x65(goods1=4010)
    if call.Done():
        """State 9"""
        # goods:4020:Glintstone Cometshard
        call = t420006100_x65(goods1=4020)
        if call.Done():
            """State 10"""
            # goods:4021:Comet
            call = t420006100_x65(goods1=4021)
            if call.Done():
                """State 11"""
                # goods:4030:Shard Spiral
                call = t420006100_x65(goods1=4030)
                if call.Done():
                    """State 12"""
                    # goods:4040:Glintstone Stars
                    call = t420006100_x65(goods1=4040)
                    if call.Done():
                        """State 13"""
                        # goods:4050:Star Shower
                        call = t420006100_x65(goods1=4050)
                        if call.Done():
                            """State 14"""
                            # goods:4060:Crystal Barrage
                            call = t420006100_x65(goods1=4060)
                            if call.Done():
                                """State 15"""
                                # goods:4070:Glintstone Arc
                                call = t420006100_x65(goods1=4070)
                                if call.Done():
                                    """State 16"""
                                    # goods:4080:Cannon of Haima
                                    call = t420006100_x65(goods1=4080)
                                    if call.Done():
                                        """State 17"""
                                        # goods:4090:Crystal Burst
                                        call = t420006100_x65(goods1=4090)
                                        if call.Done():
                                            """State 18"""
                                            # goods:4100:Shatter Earth
                                            call = t420006100_x65(goods1=4100)
                                            if call.Done():
                                                """State 19"""
                                                # goods:4110:Rock Blaster
                                                call = t420006100_x65(goods1=4110)
                                                if call.Done():
                                                    """State 20"""
                                                    # goods:4120:Gavel of Haima
                                                    call = t420006100_x65(goods1=4120)
                                                    if call.Done():
                                                        """State 21"""
                                                        # goods:4130:Terra Magica
                                                        call = t420006100_x65(goods1=4130)
                                                        if call.Done():
                                                            """State 22"""
                                                            # goods:4140:Starlight
                                                            call = t420006100_x65(goods1=4140)
                                                            if call.Done():
                                                                """State 23"""
                                                                # goods:4460:Scholar's Armament
                                                                call = t420006100_x65(goods1=4460)
                                                                if call.Done():
                                                                    """State 24"""
                                                                    # goods:4470:Scholar's Shield
                                                                    call = t420006100_x65(goods1=4470)
                                                                    if call.Done():
                                                                        """State 25"""
                                                                        # goods:4630:Thops's Barrier
                                                                        call = t420006100_x65(goods1=4630)
                                                                        if call.Done():
                                                                            """State 26"""
                                                                            # goods:4200:Comet Azur
                                                                            call = t420006100_x65(goods1=4200)
                                                                            if call.Done():
                                                                                """State 27"""
                                                                                # goods:4210:Founding Rain of Stars
                                                                                call = t420006100_x65(goods1=4210)
                                                                                if call.Done():
                                                                                    """State 28"""
                                                                                    # goods:4220:Stars of Ruin
                                                                                    call = t420006100_x65(goods1=4220)
                                                                                    if call.Done():
                                                                                        """State 29"""
                                                                                        # goods:4300:Glintblade Phalanx
                                                                                        call = t420006100_x65(goods1=4300)
                                                                                        if call.Done():
                                                                                            """State 30"""
                                                                                            # goods:4301:Carian Phalanx
                                                                                            call = t420006100_x65(goods1=4301)
                                                                                            if call.Done():
                                                                                                """State 31"""
                                                                                                # goods:4302:Greatblade Phalanx
                                                                                                call = t420006100_x65(goods1=4302)
                                                                                                if call.Done():
                                                                                                    """State 32"""
                                                                                                    # goods:4360:Rennala's Full Moon
                                                                                                    call = t420006100_x65(goods1=4360)
                                                                                                    if call.Done():
                                                                                                        """State 33"""
                                                                                                        # goods:4361:Ranni's Dark Moon
                                                                                                        call = t420006100_x65(goods1=4361)
                                                                                                        if call.Done():
                                                                                                            """State 34"""
                                                                                                            # goods:4370:Magic Downpour
                                                                                                            call = t420006100_x65(goods1=4370)
                                                                                                            if call.Done():
                                                                                                                """State 35"""
                                                                                                                # goods:4380:Loretta's Greatbow
                                                                                                                call = t420006100_x65(goods1=4380)
                                                                                                                if call.Done():
                                                                                                                    """State 36"""
                                                                                                                    # goods:4381:Loretta's Mastery
                                                                                                                    call = t420006100_x65(goods1=4381)
                                                                                                                    if call.Done():
                                                                                                                        """State 37"""
                                                                                                                        # goods:4390:Magic Glintblade
                                                                                                                        call = t420006100_x65(goods1=4390)
                                                                                                                        if call.Done():
                                                                                                                            """State 38"""
                                                                                                                            # goods:4430:Carian Greatsword
                                                                                                                            call = t420006100_x65(goods1=4430)
                                                                                                                            if call.Done():
                                                                                                                                """State 39"""
                                                                                                                                # goods:4431:Adula's Moonblade
                                                                                                                                call = t420006100_x65(goods1=4431)
                                                                                                                                if call.Done():
                                                                                                                                    """State 40"""
                                                                                                                                    # goods:4440:Carian Slicer
                                                                                                                                    call = t420006100_x65(goods1=4440)
                                                                                                                                    if call.Done():
                                                                                                                                        """State 41"""
                                                                                                                                        # goods:4450:Carian Piercer
                                                                                                                                        call = t420006100_x65(goods1=4450)
                                                                                                                                        if call.Done():
                                                                                                                                            """State 42"""
                                                                                                                                            # goods:4480:Lucidity
                                                                                                                                            call = t420006100_x65(goods1=4480)
                                                                                                                                            if call.Done():
                                                                                                                                                """State 43"""
                                                                                                                                                # goods:4640:Carian Retaliation
                                                                                                                                                call = t420006100_x65(goods1=4640)
                                                                                                                                                if call.Done():
                                                                                                                                                    """State 44"""
                                                                                                                                                    # goods:4500:Shattering Crystal
                                                                                                                                                    call = t420006100_x65(goods1=4500)
                                                                                                                                                    if call.Done():
                                                                                                                                                        """State 45"""
                                                                                                                                                        # goods:4510:Crystal Release
                                                                                                                                                        call = t420006100_x65(goods1=4510)
                                                                                                                                                        if call.Done():
                                                                                                                                                            """State 46"""
                                                                                                                                                            # goods:4520:Crystal Torrent
                                                                                                                                                            call = t420006100_x65(goods1=4520)
                                                                                                                                                            if call.Done():
                                                                                                                                                                """State 47"""
                                                                                                                                                                # goods:4600:Ambush Shard
                                                                                                                                                                call = t420006100_x65(goods1=4600)
                                                                                                                                                                if call.Done():
                                                                                                                                                                    """State 48"""
                                                                                                                                                                    # goods:4610:Night Shard
                                                                                                                                                                    call = t420006100_x65(goods1=4610)
                                                                                                                                                                    if call.Done():
                                                                                                                                                                        """State 49"""
                                                                                                                                                                        # goods:4620:Night Comet
                                                                                                                                                                        call = t420006100_x65(goods1=4620)
                                                                                                                                                                        if call.Done():
                                                                                                                                                                            """State 50"""
                                                                                                                                                                            # goods:4650:Eternal Darkness
                                                                                                                                                                            call = t420006100_x65(goods1=4650)
                                                                                                                                                                            if call.Done():
                                                                                                                                                                                """State 51"""
                                                                                                                                                                                # goods:4660:Unseen Blade
                                                                                                                                                                                call = t420006100_x65(goods1=4660)
                                                                                                                                                                                if call.Done():
                                                                                                                                                                                    """State 52"""
                                                                                                                                                                                    # goods:4670:Unseen Form
                                                                                                                                                                                    call = t420006100_x65(goods1=4670)
                                                                                                                                                                                    if call.Done():
                                                                                                                                                                                        """State 53"""
                                                                                                                                                                                        # goods:6500:Night Maiden's Mist
                                                                                                                                                                                        call = t420006100_x65(goods1=6500)
                                                                                                                                                                                        if call.Done():
                                                                                                                                                                                            """State 54"""
                                                                                                                                                                                            # goods:2004300:Miriam's Vanishing
                                                                                                                                                                                            call = t420006100_x65(goods1=2004300)
                                                                                                                                                                                            if call.Done():
                                                                                                                                                                                                """State 55"""
                                                                                                                                                                                                # goods:2004310:Glintblade Trio
                                                                                                                                                                                                call = t420006100_x65(goods1=2004310)
                                                                                                                                                                                                if call.Done():
                                                                                                                                                                                                    """State 56"""
                                                                                                                                                                                                    # goods:2004320:Rellana's Twin Moons
                                                                                                                                                                                                    call = t420006100_x65(goods1=2004320)
                                                                                                                                                                                                    if call.Done():
                                                                                                                                                                                                        """State 57"""
                                                                                                                                                                                                        call = t420006100_x65(goods1=2004330)
                                                                                                                                                                                                        if call.Done():
                                                                                                                                                                                                            """State 58"""
                                                                                                                                                                                                            # goods:2004500:Glintstone Nail
                                                                                                                                                                                                            call = t420006100_x65(goods1=2004500)
                                                                                                                                                                                                            if call.Done():
                                                                                                                                                                                                                """State 59"""
                                                                                                                                                                                                                # goods:2004510:Glintstone Nails
                                                                                                                                                                                                                call = t420006100_x65(goods1=2004510)
                                                                                                                                                                                                                if call.Done():
                                                                                                                                                                                                                    """State 60"""
                                                                                                                                                                                                                    # goods:2007410:Fleeting Microcosm
                                                                                                                                                                                                                    call = t420006100_x65(goods1=2007410)
                                                                                                                                                                                                                    if call.Done():
                                                                                                                                                                                                                        """State 61"""
                                                                                                                                                                                                                        # goods:2007420:Cherishing Fingers
                                                                                                                                                                                                                        call = t420006100_x65(goods1=2007420)
                                                                                                                                                                                                                        if call.Done():
                                                                                                                                                                                                                            """State 5"""
                                                                                                                                                                                                                            pass
                                                                                                                                                                                                                        elif GetEventFlag(2051452737):
                                                                                                                                                                                                                            """State 1"""
                                                                                                                                                                                                                            Label('L0')
                                                                                                                                                                                                                    elif GetEventFlag(2051452737):
                                                                                                                                                                                                                        Goto('L0')
                                                                                                                                                                                                                elif GetEventFlag(2051452737):
                                                                                                                                                                                                                    Goto('L0')
                                                                                                                                                                                                            elif GetEventFlag(2051452737):
                                                                                                                                                                                                                Goto('L0')
                                                                                                                                                                                                        elif GetEventFlag(2051452737):
                                                                                                                                                                                                            Goto('L0')
                                                                                                                                                                                                    elif GetEventFlag(2051452737):
                                                                                                                                                                                                        Goto('L0')
                                                                                                                                                                                                elif GetEventFlag(2051452737):
                                                                                                                                                                                                    Goto('L0')
                                                                                                                                                                                            elif GetEventFlag(2051452737):
                                                                                                                                                                                                Goto('L0')
                                                                                                                                                                                        elif GetEventFlag(2051452737):
                                                                                                                                                                                            Goto('L0')
                                                                                                                                                                                    elif GetEventFlag(2051452737):
                                                                                                                                                                                        Goto('L0')
                                                                                                                                                                                elif GetEventFlag(2051452737):
                                                                                                                                                                                    Goto('L0')
                                                                                                                                                                            elif GetEventFlag(2051452737):
                                                                                                                                                                                Goto('L0')
                                                                                                                                                                        elif GetEventFlag(2051452737):
                                                                                                                                                                            Goto('L0')
                                                                                                                                                                    elif GetEventFlag(2051452737):
                                                                                                                                                                        Goto('L0')
                                                                                                                                                                elif GetEventFlag(2051452737):
                                                                                                                                                                    Goto('L0')
                                                                                                                                                            elif GetEventFlag(2051452737):
                                                                                                                                                                Goto('L0')
                                                                                                                                                        elif GetEventFlag(2051452737):
                                                                                                                                                            Goto('L0')
                                                                                                                                                    elif GetEventFlag(2051452737):
                                                                                                                                                        Goto('L0')
                                                                                                                                                elif GetEventFlag(2051452737):
                                                                                                                                                    Goto('L0')
                                                                                                                                            elif GetEventFlag(2051452737):
                                                                                                                                                Goto('L0')
                                                                                                                                        elif GetEventFlag(2051452737):
                                                                                                                                            Goto('L0')
                                                                                                                                    elif GetEventFlag(2051452737):
                                                                                                                                        Goto('L0')
                                                                                                                                elif GetEventFlag(2051452737):
                                                                                                                                    Goto('L0')
                                                                                                                            elif GetEventFlag(2051452737):
                                                                                                                                Goto('L0')
                                                                                                                        elif GetEventFlag(2051452737):
                                                                                                                            Goto('L0')
                                                                                                                    elif GetEventFlag(2051452737):
                                                                                                                        Goto('L0')
                                                                                                                elif GetEventFlag(2051452737):
                                                                                                                    Goto('L0')
                                                                                                            elif GetEventFlag(2051452737):
                                                                                                                Goto('L0')
                                                                                                        elif GetEventFlag(2051452737):
                                                                                                            Goto('L0')
                                                                                                    elif GetEventFlag(2051452737):
                                                                                                        Goto('L0')
                                                                                                elif GetEventFlag(2051452737):
                                                                                                    Goto('L0')
                                                                                            elif GetEventFlag(2051452737):
                                                                                                Goto('L0')
                                                                                        elif GetEventFlag(2051452737):
                                                                                            Goto('L0')
                                                                                    elif GetEventFlag(2051452737):
                                                                                        Goto('L0')
                                                                                elif GetEventFlag(2051452737):
                                                                                    Goto('L0')
                                                                            elif GetEventFlag(2051452737):
                                                                                Goto('L0')
                                                                        elif GetEventFlag(2051452737):
                                                                            Goto('L0')
                                                                    elif GetEventFlag(2051452737):
                                                                        Goto('L0')
                                                                elif GetEventFlag(2051452737):
                                                                    Goto('L0')
                                                            elif GetEventFlag(2051452737):
                                                                Goto('L0')
                                                        elif GetEventFlag(2051452737):
                                                            Goto('L0')
                                                    elif GetEventFlag(2051452737):
                                                        Goto('L0')
                                                elif GetEventFlag(2051452737):
                                                    Goto('L0')
                                            elif GetEventFlag(2051452737):
                                                Goto('L0')
                                        elif GetEventFlag(2051452737):
                                            Goto('L0')
                                    elif GetEventFlag(2051452737):
                                        Goto('L0')
                                elif GetEventFlag(2051452737):
                                    Goto('L0')
                            elif GetEventFlag(2051452737):
                                Goto('L0')
                        elif GetEventFlag(2051452737):
                            Goto('L0')
                    elif GetEventFlag(2051452737):
                        Goto('L0')
                elif GetEventFlag(2051452737):
                    Goto('L0')
            elif GetEventFlag(2051452737):
                Goto('L0')
        elif GetEventFlag(2051452737):
            Goto('L0')
    elif GetEventFlag(2051452737):
        Goto('L0')
    """State 62"""
    return 0

