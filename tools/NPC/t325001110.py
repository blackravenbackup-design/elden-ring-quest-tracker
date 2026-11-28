# -*- coding: utf-8 -*-
def t325001110_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t325001110_x7(flag1=3903, flag2=3901, flag3=3902, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode2=1, mode3=1)
    Quit()

def t325001110_1000():
    """State 0,2,3"""
    assert t325001110_x36()
    """State 1"""
    EndMachine(1000)
    Quit()

def t325001110_2000():
    """State 0,2,3"""
    assert t325001110_x37()
    """State 1"""
    EndMachine(2000)
    Quit()

def t325001110_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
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

def t325001110_x1():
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

def t325001110_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t325001110_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t325001110_x4(action1=23251004):
    """State 0,1"""
    # action:23251004:"Handed over the Black Knifeprint"
    OpenGenericDialog(DialogBoxType.CenterBottom1, action1, DialogResult.Left, DialogBoxStyle.OrnateNoOptions, 1)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    return 0

def t325001110_x5(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t325001110_x21()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t325001110_x1()
    else:
        """State 4,7"""
        call = t325001110_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t325001110_x1()
    """State 9"""
    return 0

def t325001110_x6():
    """State 0,1"""
    assert t325001110_x1()
    """State 2"""
    return 0

def t325001110_x7(flag1=3903, flag2=3901, flag3=3902, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode2=1, mode3=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t325001110_x24(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode2=mode2, mode3=mode3)
        assert IsClientPlayer()
        """State 1"""
        call = t325001110_x23()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t325001110_x8(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode2=1, mode3=1):
    """State 0"""
    while True:
        """State 2"""
        call = t325001110_x11(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t325001110_x15(val1=val1, z1=z1)
            def WhilePaused():
                ChangeCameraIf(GetDistanceToPlayer() > 2.5, -1)
                RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
                GiveSpEffectToPlayer(9640)
                SetLookAtEntityForTalkIf(mode2 == 1, -1, 0)
                SetLookAtEntityForTalkIf(mode3 == 1, 0, -1)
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
            call = t325001110_x17(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t325001110_x28() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t325001110_x13(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t325001110_x9(val2=10, val3=12):
    """State 0,1"""
    call = t325001110_x19(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t325001110_x5(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t325001110_x10(flag1=3903, val2=10, val3=12):
    """State 0,8"""
    assert t325001110_x35()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t325001110_x22()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t325001110_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t325001110_x11(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t325001110_x12(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t325001110_x0(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t325001110_x12(machine1=_, val6=_):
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

def t325001110_x13(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t325001110_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t325001110_x14()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t325001110_x29()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t325001110_x14():
    """State 0,1"""
    assert t325001110_x12(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t325001110_x15(val1=5, z1=1):
    """State 0,2"""
    assert t325001110_x25()
    """State 1"""
    call = t325001110_x16()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t325001110_x27()
    """State 4"""
    return 0

def t325001110_x16():
    """State 0,1"""
    assert t325001110_x12(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t325001110_x17(val5=12):
    """State 0,1"""
    call = t325001110_x18()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t325001110_x28()
    """State 3"""
    return 0

def t325001110_x18():
    """State 0,1"""
    assert t325001110_x12(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t325001110_x19(val2=10, val3=12):
    """State 0,5"""
    assert t325001110_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t325001110_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t325001110_x30()
    """Unused"""
    """State 6"""
    return 0

def t325001110_x20():
    """State 0,2"""
    call = t325001110_x12(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t325001110_x21():
    """State 0,1"""
    assert t325001110_x12(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t325001110_x22():
    """State 0,1"""
    assert t325001110_x12(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t325001110_x23():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t325001110_x24(flag1=3903, flag2=3901, flag3=3902, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode2=1, mode3=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t325001110_x8(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode2=mode2, mode3=mode3)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t325001110_x10(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t325001110_x9(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t325001110_x34() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t325001110_x25():
    """State 0,1"""
    assert t325001110_x26()
    """State 2"""
    return 0

def t325001110_x26():
    """State 0,1"""
    assert t325001110_x12(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t325001110_x27():
    """State 0,1"""
    call = t325001110_x12(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t325001110_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t325001110_x28():
    """State 0,1"""
    call = t325001110_x12(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t325001110_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t325001110_x29():
    """State 0,1"""
    call = t325001110_x12(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t325001110_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t325001110_x30():
    """State 0,1"""
    call = t325001110_x12(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t325001110_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t325001110_x31(text2=_, flag9=_, mode5=1):
    """State 0,5"""
    assert t325001110_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 0)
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

def t325001110_x32(text1=_, mode4=1):
    """State 0,4"""
    assert t325001110_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t325001110_x33():
    """State 0,1"""
    assert t325001110_x12(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t325001110_x34():
    """State 0,1"""
    assert t325001110_x1()
    """State 2"""
    return 0

def t325001110_x35():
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

def t325001110_x36():
    """State 0,1"""
    if GetEventFlag(3905):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t325001110_x38()
    elif GetEventFlag(3907):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t325001110_x39()
    elif GetEventFlag(3908):
        """State 5"""
        assert t325001110_x40()
    else:
        """State 2"""
        pass
    """State 6"""
    return 0

def t325001110_x37():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    assert t325001110_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000)
    """State 2"""
    return 0

def t325001110_x38():
    """State 0,1"""
    if GetEventFlag(10009606):
        """State 3"""
        assert t325001110_x44()
    else:
        """State 2"""
        assert t325001110_x41()
    """State 4"""
    return 0

def t325001110_x39():
    """State 0,1"""
    if GetEventFlag(11109505):
        """State 3"""
        assert t325001110_x70()
    else:
        """State 2"""
        assert t325001110_x67()
    """State 4"""
    return 0

def t325001110_x40():
    """State 0,2"""
    # talk:32504700:"<sleeping>"
    assert t325001110_x31(text2=32504700, flag9=11109535, mode5=1)
    """State 1"""
    SetEventFlag(10009619, FlagState.On)
    SetEventFlag(10009617, FlagState.On)
    """State 3"""
    return 0

def t325001110_x41():
    """State 0,1"""
    if not GetEventFlag(10009605):
        """State 2"""
        # talk:32500100:"Ah, nice to meet you."
        # talk:32500101:"The pleasure's mine. Rogier's the name. A sorcerer, as you might have guessed."
        # talk:32500102:"I'm looking for a little something, here in the castle."
        # talk:32500103:"When I'm not hotfooting it from the troops, that is."
        # talk:32500104:"But enough about me, what are you doing here in Stormveil Castle?"
        # talk:32500105:"This place is bristling with Tarnished hunters, you know. They sacrifice our kind, for grafting."
        # talk:32500106:"Not exactly a place I'd stroll into without a purpose in mind..."
        assert t325001110_x32(text1=32500100, mode4=1)
    else:
        """State 3"""
        # talk:32500700:"Oh? Something bothering you?"
        # talk:32500701:"Or are you just trying to pass the time?"
        # talk:32500702:"I'm curious how you ended up inside this castle."
        assert t325001110_x32(text1=32500700, mode4=1)
    """State 4"""
    assert t325001110_x42()
    """State 5"""
    return 0

def t325001110_x42():
    """State 0,7"""
    ClearPreviousMenuSelection()
    """State 1"""
    ClearTalkListData()
    """State 2"""
    # action:23251000:"I'm here to defeat Godrick"
    AddTalkListData(1, 23251000, -1)
    # action:23251001:"I can't tell you"
    AddTalkListData(2, 23251001, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    """State 4"""
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 5"""
    if GetTalkListEntryResult() == 1:
        """State 12"""
        # talk:32500200:"I see. Here to challenge Godrick, and lay your hands upon a Great Rune, are you?"
        # talk:32500201:"You can see it then, I take it? The guidance of grace."
        # talk:32500202:"Well, enjoy it while you can."
        # talk:32500203:"I'm Tarnished, like you."
        # talk:32500204:"But unlike you, I've seen neither hide nor hair of this guidance for the longest time."
        # talk:32500205:"Still, I won't forget how it felt when I first came here, to the Lands Between."
        # talk:32500206:"I'm privy to a few magical battle arts."
        # talk:32500207:"Would you care to learn one?"
        # talk:32500208:"As a fellow Tarnished, once guided by grace. I'd love to help you out, if it please."
        assert t325001110_x32(text1=32500200, mode4=1)
        """State 9"""
        SetEventFlag(10009606, FlagState.On)
        SetEventFlag(10009617, FlagState.On)
        SetEventFlag(10009616, FlagState.On)
        SetEventFlag(10009619, FlagState.On)
        """State 11"""
        assert t325001110_x43(mode1=0)
    elif GetTalkListEntryResult() == 2:
        """State 10"""
        # talk:32500600:"Of course. I understand."
        # talk:32500601:"Why place trust in a perfect stranger?"
        # talk:32500602:"Be safe, then, stranger."
        # talk:32500603:"Watch you don't get sacrificed, eh. I'll do the same."
        assert t325001110_x32(text1=32500600, mode4=1)
        """State 8"""
        SetEventFlag(10009605, FlagState.On)
        SetEventFlag(10009617, FlagState.On)
        SetEventFlag(10009616, FlagState.On)
        SetEventFlag(10009619, FlagState.On)
    else:
        """State 6"""
        pass
    """State 13"""
    return 0

def t325001110_x43(mode1=_):
    """State 0,8"""
    if mode1 == 1:
        """State 7"""
        SetEventFlag(11102750, FlagState.On)
    else:
        """State 1"""
        SetEventFlag(10002770, FlagState.On)
    while Loop('mainloop'):
        """State 2"""
        ClearPreviousMenuSelection()
        while True:
            """State 3"""
            Label('L0')
            ClearTalkListData()
            """State 20"""
            assert t325001110_x56()
            """State 4"""
            ShowShopMessage(TalkOptionsType.Regular)
            """State 5"""
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 6"""
            if GetTalkListEntryResult() == 1:
                Break('mainloop')
            elif GetTalkListEntryResult() == 2:
                """State 9"""
                assert t325001110_x45()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 3:
                """State 10"""
                assert t325001110_x46()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 4:
                """State 11"""
                assert t325001110_x47()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 5:
                """State 13"""
                assert t325001110_x49()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 6:
                """State 14"""
                assert t325001110_x50()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 7:
                """State 21"""
                assert t325001110_x65()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 8:
                """State 15"""
                assert t325001110_x51()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 9:
                """State 22"""
                assert t325001110_x66()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 10:
                """State 16"""
                assert t325001110_x52()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 11:
                """State 18"""
                assert t325001110_x54()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 12:
                """State 17"""
                assert t325001110_x53()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 13:
                """State 19"""
                assert t325001110_x55()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 14:
                """State 23"""
                assert t325001110_x71()
                Continue('mainloop')
            else:
                """State 24"""
                return 0
    """State 12"""
    assert t325001110_x48()
    Goto('L0')

def t325001110_x44():
    """State 0,1"""
    if not GetEventFlag(10002770):
        """State 2"""
        # talk:32500400:"Oh hello there, good to see you safe."
        # talk:32500401:"Stopping by to learn a battle art or two?"
        assert t325001110_x32(text1=32500400, mode4=1)
    else:
        """State 3"""
        # talk:32500300:"Oh? Keen to learn another battle art, are we?"
        assert t325001110_x32(text1=32500300, mode4=1)
    """State 4"""
    assert t325001110_x43(mode1=0)
    """State 5"""
    return 0

def t325001110_x45():
    """State 0,2"""
    # talk:32500500:"The battle art you've learned is of the glintstone family."
    # talk:32500501:"They were conceived at the great Academy of Raya Lucaria, to the north of this castle."
    # talk:32500502:"In the past, they obeyed laws which contravened the Golden Order, or so I'm told."
    # talk:32500503:"Fascinating, isn't it?"
    # talk:32500504:"That the Golden Order was pliable enough to absorb practices that contradicted itself in the past."
    # talk:32500505:"With the Order broken, twisted, and in need of repair,"
    # talk:32500506:"such adaptability is more important now than ever."
    assert t325001110_x31(text2=32500500, flag9=10009608, mode5=1)
    """State 1"""
    SetEventFlag(11109538, FlagState.On)
    """State 3"""
    return 0

def t325001110_x46():
    """State 0,3"""
    if GetEventFlag(10009616):
        """State 4"""
        # talk:32502100:"Ah, you defeated Godrick and claimed yourself a Great Rune."
        # talk:32502101:"Mm, looks like we both got we wanted out of Stormveil, didn't we."
        # talk:32502102:"Well done, friend."
        # talk:32502103:"Something to mark the occasion. Go on, take it."
        assert t325001110_x32(text1=32502100, mode4=1)
    else:
        """State 7"""
        # talk:32502120:"Ah, you defeated Godrick and claimed yourself a Great Rune."
        # talk:32502121:"Well done, friend."
        # talk:32502122:"Something to mark the occasion. Go on, take it."
        assert t325001110_x32(text1=32502120, mode4=1)
    """State 2"""
    SetEventFlag(11109538, FlagState.On)
    """State 1"""
    SetEventFlag(11109520, FlagState.On)
    """State 5"""
    assert t325001110_x3(lot1=103500)
    """State 6"""
    # talk:32502150:"As you might've guessed, I still can't move. My fighting days are behind me."
    # talk:32502151:"No need to be polite, I've no use for it anymore."
    assert t325001110_x32(text1=32502150, mode4=1)
    """State 8"""
    return 0

def t325001110_x47():
    """State 0,2"""
    # talk:32502200:"The misshapen corpse under Stormveil?"
    # talk:32502201:"That is a sacred relic. Of the black knives plot. As that famed night of assassination is known."
    # talk:32502202:"It happened during the Golden Age of the Erdtree, long before the shattering of the Elden Ring."
    # talk:32502203:"Someone stole a fragment of the Rune of Death from Maliketh, the Black Blade."
    # talk:32502204:"And on a bitter night, murdered Godwyn the Golden."
    # talk:32502205:"That was the first recorded Death of a demigod in all history."
    # talk:32502206:"And it became the catalyst. Soon, the Elden Ring was smashed, and thus sprang forth the war known as the Shattering."
    # talk:32502207:"I once wished to become a scholar, you see. I've spent many an hour scouring the archives for knowledge of that fateful plot."
    # talk:32502208:"The world has grown crooked, and if you intend to put it to rights,"
    # talk:32502209:"You'd better understand what happened to make it this way, mm?"
    # talk:32502210:"And...that thing is to blame for the shape I'm in now..."
    # talk:32502211:"I urge the utmost caution. Don't disturb the corpse more than necessary..."
    assert t325001110_x31(text2=32502200, flag9=11109521, mode5=1)
    """State 1"""
    SetEventFlag(11109538, FlagState.On)
    """State 3"""
    return 0

def t325001110_x48():
    """State 0,4"""
    ClearTalkActionState()
    """State 1"""
    OpenRegularShop(100200, 100224)
    assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 2"""
    if DidYouDoSomethingInTheMenu(0):
        """State 3"""
        SetEventFlag(10009609, FlagState.On)
    else:
        pass
    """State 5"""
    return 0

def t325001110_x49():
    """State 0,3"""
    # talk:32502300:"This...is a black knifeprint!"
    # talk:32502301:"I can scarcely believe you managed to get your hands on this!"
    # talk:32502302:"You recall our conversation about the Night of the Black Knives, yes?"
    # talk:32502303:"They say the assassins who carried out the deed were scions of the Eternal City."
    # talk:32502304:"A group entirely of women, arrayed in armour of silver under cloaks which fooled the eye."
    # talk:32502305:"The knives they wielded though, were imparted with the power of the Rune of Death through sinister rite."
    # talk:32502306:"Please, I beg of you, lend me the knifeprint for a time."
    # talk:32502307:"I'd love nothing more than to tease out its secrets."
    # talk:32502308:"Though only a fragment, a very specific ritual had to be performed to impart the power of the Rune of Death."
    # talk:32502309:"Traces of the one who performed the rite are sure to remain in the imprint..."
    # talk:32502310:"Half my body has been suffused with Death. I'm certain it will help me see."
    assert t325001110_x32(text1=32502300, mode4=1)
    """State 1"""
    SetEventFlag(11109527, FlagState.On)
    SetEventFlag(11109517, FlagState.On)
    # eventflag:400357:lot:103510:Black Knifeprint
    SetEventFlag(400357, FlagState.Off)
    """State 2"""
    # goods:8172:Black Knifeprint
    PlayerEquipmentQuantityChange(ItemType.Goods, 8172, -1)
    """State 4"""
    # action:23251004:"Handed over the Black Knifeprint"
    assert t325001110_x4(action1=23251004)
    """State 5"""
    return 0

def t325001110_x50():
    """State 0,1,3"""
    # talk:32503100:"I have some idea of Ranni's potential whereabouts."
    # talk:32503101:"There's a manor to the north of the Academy of Raya Lucaria."
    # talk:32503102:"It is the familial home of the Carian royals from whom Ranni descends."
    # talk:32503103:"There's been talk of the old royals' vassals gathering there in recent years"
    # talk:32503104:"Ranni's whereabouts since the Shattering are a well-kept secret. She hasn't been seen even once."
    # talk:32503105:"But I suspect she might have returned to the manor in which she was born..."
    assert t325001110_x31(text2=32503100, flag9=11109507, mode5=1)
    """State 2"""
    SetEventFlag(11109538, FlagState.On)
    """State 4"""
    return 0

def t325001110_x51():
    """State 0,1,3"""
    # talk:32504000:"I see..."
    # talk:32504001:"When Ranni shed her flesh, she shed the cursemark, too."
    # talk:32504002:"You know, not everyone would trust such a tale..."
    # talk:32504003:"But, if she in her current form is nothing more than the living doll you profess..."
    # talk:32504004:"Then perhaps it's true after all."
    # talk:32504005:"Hmm."
    # talk:32504006:"Forgive the bluntness of the notion, but..."
    # talk:32504007:"How would you like to become one of Ranni's vassals?"
    # talk:32504008:"Ah, only in order to get what we want, of course."
    # talk:32504009:"The location of the body which bore the cursemark, which right now I haven't the faintest."
    # talk:32504010:"And the best way to find out is for you to enter her service and take a poke around on the sly."
    # talk:32504011:"I know you've got what it takes."
    # talk:32504012:"Not only are you a superb fighter, but people want to trust you. I've seen it."
    assert t325001110_x31(text2=32504000, flag9=11109518, mode5=1)
    """State 2"""
    SetEventFlag(11109538, FlagState.On)
    """State 4"""
    return 0

def t325001110_x52():
    """State 0,2"""
    # talk:32502700:"Ah, so you've met D."
    # talk:32502701:"D is an old friend."
    # talk:32502702:"We found ourselves journeying together for a time, bound by our exploration of Death."
    # talk:32502703:"But our paths have since diverged. Never again to cross."
    # talk:32502704:"Though that's hardly an uncommon fate for two friends."
    assert t325001110_x31(text2=32502700, flag9=11109522, mode5=1)
    """State 1"""
    SetEventFlag(11109538, FlagState.On)
    """State 3"""
    return 0

def t325001110_x53():
    """State 0,2"""
    # talk:32503300:"I'm afraid there's something I must tell you."
    # talk:32503301:"Do you know of Those Who Live in Death?"
    # talk:32503302:"The very notion of life in death defies the Golden Order."
    # talk:32503303:"By D's account, these defiled fiends must be expunged."
    # talk:32503304:"But truth be told, I seek the cursemark to save them."
    # talk:32503305:"You may find this peculiar,"
    # talk:32503306:"but I discovered something in my examination of the Night of the Black Knives."
    # talk:32503307:"These souls have committed no offence. They have every right to life, only, they happened to touch upon a flaw in the Order."
    assert t325001110_x31(text2=32503300, flag9=11109523, mode5=1)
    """State 1"""
    SetEventFlag(11109538, FlagState.On)
    """State 3"""
    return 0

def t325001110_x54():
    """State 0,2"""
    # talk:32504500:"D was telling me."
    # talk:32504501:"That he discovered the mark of the centipede."
    # talk:32504502:"The centipede is an ancient symbol of the cursemark."
    # talk:32504503:"As long as whoever finds and uses it is not nefarious by nature,"
    # talk:32504504:"then we may be able to form an alliance."
    # talk:32504505:"If only I could speak to them in person."
    # talk:32504506:"And if they were like you, all the better."
    assert t325001110_x31(text2=32504500, flag9=11109525, mode5=1)
    """State 1"""
    SetEventFlag(11109538, FlagState.On)
    """State 3"""
    return 0

def t325001110_x55():
    """State 0,2"""
    # talk:32503400:"Yes, indeed."
    # talk:32503401:"If D knew what drives me now,"
    # talk:32503402:"he would surely boil over with rage."
    # talk:32503403:"Or perhaps, he would even feel some pity."
    # talk:32503404:"But no need to fret, none of that will come to pass."
    # talk:32503405:"I can tell a good lie when I need to."
    assert t325001110_x31(text2=32503400, flag9=11109524, mode5=1)
    """State 1"""
    SetEventFlag(11109538, FlagState.On)
    """State 3"""
    return 0

def t325001110_x56():
    """State 0,1"""
    # action:23250000:"Learn skills"
    AddTalkListData(1, 23250000, -1)
    if GetEventFlag(3905):
        """State 3"""
        # action:23250001:"Talk"
        AddTalkListDataIf(not GetEventFlag(10009608) and GetEventFlag(10009609), 2, 23250001, -1)
    else:
        """State 4"""
        assert t325001110_x57()
    """State 2"""
    # action:20000009:"Leave"
    AddTalkListData(99, 20000009, -1)
    """State 5"""
    return 0

def t325001110_x57():
    """State 0,1"""
    assert t325001110_x58()
    """State 2"""
    assert t325001110_x59()
    """State 3"""
    assert t325001110_x60()
    """State 4"""
    return 0

def t325001110_x58():
    """State 0,1"""
    SetEventFlag(10009618, FlagState.Off)
    SetEventFlag(11109511, FlagState.Off)
    SetEventFlag(11109512, FlagState.Off)
    SetEventFlag(11109508, FlagState.Off)
    SetEventFlag(11109510, FlagState.Off)
    SetEventFlag(11109509, FlagState.Off)
    SetEventFlag(11109513, FlagState.Off)
    SetEventFlag(11109516, FlagState.Off)
    SetEventFlag(11109514, FlagState.Off)
    SetEventFlag(11109515, FlagState.Off)
    SetEventFlag(11109541, FlagState.Off)
    SetEventFlag(11109542, FlagState.Off)
    SetEventFlag(11109531, FlagState.Off)
    """State 2"""
    assert t325001110_x61()
    """State 3"""
    assert t325001110_x62()
    """State 4"""
    assert t325001110_x63()
    """State 5"""
    assert t325001110_x64()
    """State 6"""
    return 0

def t325001110_x59():
    """State 0,1"""
    assert t325001110_x72()
    """State 2"""
    assert t325001110_x73()
    """State 3"""
    return 0

def t325001110_x60():
    """State 0,1"""
    # action:23250002:"I've defeated Godrick"
    AddTalkListDataIf(GetEventFlag(11109511), 3, 23250002, -1)
    # action:23250015:"Talk"
    AddTalkListDataIf(GetEventFlag(11109531) and not GetEventFlag(11109532), 14, 23250015, -1)
    # action:23250003:"About the corpse under Stormveil"
    AddTalkListDataIf(GetEventFlag(11109512), 4, 23250003, -1)
    # action:23250004:"Give the Black Knifeprint"
    AddTalkListDataIf(GetEventFlag(11109508), 5, 23250004, -1)
    # action:23250013:"Ranni's whereabouts"
    AddTalkListDataIf(GetEventFlag(11109510), 6, 23250013, -1)
    # action:23250005:"Ranni cast off her cursemark"
    AddTalkListDataIf(GetEventFlag(11109509), 8, 23250005, -1)
    # action:23250007:"About D"
    AddTalkListDataIf(GetEventFlag(11109513), 10, 23250007, -1)
    # action:23250011:"About D"
    AddTalkListDataIf(GetEventFlag(11109516), 11, 23250011, -1)
    # action:23250008:"Why do you want a cursemark?"
    AddTalkListDataIf(GetEventFlag(11109514), 12, 23250008, -1)
    # action:23250009:"About D"
    AddTalkListDataIf(GetEventFlag(11109515), 13, 23250009, -1)
    # action:23250001:"Talk"
    AddTalkListDataIf(GetEventFlag(10009618), 2, 23250001, -1)
    # action:23250014:"Ranni's whereabouts"
    AddTalkListDataIf(GetEventFlag(11109541), 7, 23250014, -1)
    # action:23250010:"Rogier's proposition"
    AddTalkListDataIf(GetEventFlag(11109542), 9, 23250010, -1)
    # action:23250015:"Talk"
    AddTalkListDataIf(GetEventFlag(11109531) and GetEventFlag(11109532), 14, 23250015, -1)
    """State 2"""
    return 0

def t325001110_x61():
    """State 0,3"""
    if GetEventFlag(1034509410) or GetEventFlag(1034509431):
        """State 15"""
        if GetEventFlag(11109532):
            pass
        else:
            """State 16"""
            SetEventFlag(11109531, FlagState.On)
    else:
        """State 14"""
        if GetEventFlag(11109528):
            """State 1"""
            if GetEventFlag(11109521):
                pass
            else:
                """State 4"""
                Label('L0')
                SetEventFlag(11109512, FlagState.On)
                Goto('L1')
        else:
            """State 17"""
            if GetEventFlag(11109521):
                pass
            else:
                """State 18"""
                # goods:8172:Black Knifeprint
                if ComparePlayerInventoryNumber(ItemType.Goods, 8172, CompareType.GreaterOrEqual, 1, False):
                    """State 19"""
                    Goto('L0')
                else:
                    Goto('L1')
        """State 10"""
        # goods:8172:Black Knifeprint
        if (GetEventFlag(11109527) or ComparePlayerInventoryNumber(ItemType.Goods, 8172, CompareType.GreaterOrEqual,
            1, False)):
            """State 2"""
            if GetEventFlag(11109527):
                """State 20"""
                if GetEventFlag(11109506):
                    """State 11"""
                    if GetEventFlag(1034509409):
                        """State 8"""
                        if GetEventFlag(11109518):
                            """State 13"""
                            SetEventFlag(11109542, FlagState.On)
                        else:
                            """State 9"""
                            SetEventFlag(11109509, FlagState.On)
                    else:
                        """State 6"""
                        if GetEventFlag(11109507):
                            """State 12"""
                            SetEventFlag(11109541, FlagState.On)
                        else:
                            """State 7"""
                            SetEventFlag(11109510, FlagState.On)
                else:
                    pass
            else:
                """State 5"""
                SetEventFlag(11109508, FlagState.On)
        else:
            pass
    """State 21"""
    Label('L1')
    return 0

def t325001110_x62():
    """State 0,1"""
    if GetEventFlag(1044399206):
        """State 2"""
        if GetEventFlag(11109522):
            """State 6"""
            if True:
                """State 4"""
                if GetEventFlag(11109525):
                    pass
                else:
                    """State 5"""
                    SetEventFlag(11109516, FlagState.On)
            else:
                pass
        else:
            """State 3"""
            SetEventFlag(11109513, FlagState.On)
    else:
        pass
    """State 7"""
    return 0

def t325001110_x63():
    """State 0,1"""
    if GetEventFlag(11109522) and GetEventFlag(11109507):
        """State 2"""
        if GetEventFlag(11109523):
            """State 6"""
            if True:
                """State 4"""
                if GetEventFlag(11109524):
                    pass
                else:
                    """State 5"""
                    SetEventFlag(11109515, FlagState.On)
            else:
                pass
        else:
            """State 3"""
            SetEventFlag(11109514, FlagState.On)
    else:
        pass
    """State 7"""
    return 0

def t325001110_x64():
    """State 0,1"""
    SetEventFlagIf(not GetEventFlag(10009608) and GetEventFlag(10009609), 10009618, FlagState.On)
    """State 2"""
    SetEventFlagIf(not GetEventFlag(11109520), 11109511, FlagState.On)
    """State 3"""
    return 0

def t325001110_x65():
    """State 0,1"""
    # talk:32503200:"If Lunar Princess Ranni truly is the one who plotted that fateful night,"
    # talk:32503201:"then she should bear the cursemark of Destined Death somewhere upon her flesh."
    # talk:32503202:"Would you be willing to procure it for me?"
    # talk:32503203:"She may have returned to the manor that is her home."
    # talk:32503204:"The Royal Carian residence to the north of the Academy of Raya Lucaria."
    assert t325001110_x32(text1=32503200, mode4=1)
    """State 2"""
    return 0

def t325001110_x66():
    """State 0,1"""
    # talk:32504100:"Can you become Ranni's vassal to advance our agenda?"
    # talk:32504101:"While in her service, you'll be able to take a poke around on the sly."
    # talk:32504102:"And determine the location of her original body that bears the cursemark."
    # talk:32504103:"I realise that I'm asking you to put yourself in grave danger."
    # talk:32504104:"But I know you've got what it takes. Quite possibly the only one, in fact."
    assert t325001110_x32(text1=32504100, mode4=1)
    """State 2"""
    return 0

def t325001110_x67():
    """State 0,1"""
    if GetEventFlag(10009616):
        """State 3"""
        assert t325001110_x69()
    else:
        """State 2"""
        assert t325001110_x68()
    """State 4"""
    return 0

def t325001110_x68():
    """State 0,1"""
    if GetEventFlag(11109530):
        """State 4"""
        # talk:32502900:"Ah, I know."
        # talk:32502901:"I'm privy to a few magical battle arts."
        # talk:32502902:"Would you care to learn one?"
        # talk:32502903:"Time can move rather slowly, stuck here, you know."
        # talk:32502904:"A little conversation goes a long way."
        assert t325001110_x31(text2=32502900, flag9=11109505, mode5=1)
        """State 5"""
        assert t325001110_x43(mode1=1)
    else:
        """State 3"""
        # talk:32502800:"Pleased to meet you."
        # talk:32502801:"The name's Rogier. A sorcerer, by trade."
        # talk:32502802:"But now I'm in this sorry state."
        # talk:32502803:"I had a little mishap, and now I can't move."
        # talk:32502804:"As you might guess, it's far from ideal..."
        assert t325001110_x32(text1=32502800, mode4=1)
        """State 2"""
        SetEventFlag(11109530, FlagState.On)
        SetEventFlag(10009617, FlagState.On)
        SetEventFlag(10009619, FlagState.On)
    """State 6"""
    return 0

def t325001110_x69():
    """State 0,1"""
    # talk:32502000:"Ah, we meet again after all."
    # talk:32502001:"I apologise for any offence given by my bearing, but I'm quite unable to move, you see."
    # talk:32502002:"So. What do you need?"
    assert t325001110_x31(text2=32502000, flag9=11109505, mode5=1)
    """State 2"""
    assert t325001110_x43(mode1=1)
    """State 3"""
    return 0

def t325001110_x70():
    """State 0,1"""
    if GetEventFlag(11109529) and not GetEventFlag(11109506):
        """State 3"""
        # talk:32503000:"Ahh, hello. I was hoping to see you."
        # talk:32503001:"My examination is complete. Here's the knifeprint back, with my thanks."
        assert t325001110_x31(text2=32503000, flag9=11109506, mode5=1)
        """State 8"""
        # lot:103510:Black Knifeprint
        assert t325001110_x3(lot1=103510)
        """State 7"""
        # talk:32503050:"Now, I have a fairly good idea who performed the rite upon the blade. The person who orchestrated the Night of the Black Knives."
        # talk:32503051:"Lunar Princess Ranni. One of the children born to King Consort Radagon and his first wife, Rennala."
        # talk:32503052:"Demigod and sister to General Radahn and Praetor Rykard."
        # talk:32503053:"Her's was the name I discovered in the imprint."
        # talk:32503054:"Truly, you have my thanks."
        # talk:32503055:"But, if I might be so bold, I would also like to ask something more of you."
        # talk:32503056:"If Ranni truly is the one who plotted that fateful night,"
        # talk:32503057:"then she should bear the cursemark of Destined Death somewhere upon her flesh."
        # talk:32503058:"I would like you to procure it for me."
        # talk:32503059:"And then all will be laid bare. I will have the answers I have sought for so long."
        assert t325001110_x32(text1=32503050, mode4=1)
    else:
        """State 2"""
        if not GetEventFlag(11102750):
            """State 5"""
            # talk:32502600:"Always good to see you safe."
            # talk:32502601:"So. What do you need?"
            assert t325001110_x32(text1=32502600, mode4=1)
        else:
            """State 6"""
            # talk:32502400:"Oh, still need something?"
            assert t325001110_x32(text1=32502400, mode4=1)
    """State 4"""
    assert t325001110_x43(mode1=1)
    """State 9"""
    return 0

def t325001110_x71():
    """State 0,1"""
    # talk:32504600:"Hmm. Maybe I should tell you."
    # talk:32504601:"Lately, I feel I'm on the precipice..."
    # talk:32504602:"Of falling into a deep...fathomless slumber."
    # talk:32504603:"And I have an inkling it could spell trouble for you, somehow."
    # talk:32504604:"So I just wanted to get the apology out of the way, beforehand."
    # talk:32504605:"Since you're so scary and all."
    assert t325001110_x31(text2=32504600, flag9=11109532, mode5=1)
    """State 2"""
    return 0

def t325001110_x72():
    """State 0,5"""
    if GetEventFlag(11109513):
        """State 6"""
        SetEventFlag(11109516, FlagState.Off)
        SetEventFlag(11109514, FlagState.Off)
        SetEventFlag(11109515, FlagState.Off)
    else:
        """State 1"""
        if GetEventFlag(11109514):
            """State 2"""
            SetEventFlag(11109513, FlagState.Off)
            SetEventFlag(11109516, FlagState.Off)
            SetEventFlag(11109515, FlagState.Off)
        else:
            """State 3"""
            if GetEventFlag(11109515):
                """State 4"""
                SetEventFlag(11109513, FlagState.Off)
                SetEventFlag(11109516, FlagState.Off)
                SetEventFlag(11109514, FlagState.Off)
            else:
                """State 7"""
                if GetEventFlag(11109516):
                    """State 8"""
                    SetEventFlag(11109513, FlagState.Off)
                    SetEventFlag(11109514, FlagState.Off)
                    SetEventFlag(11109515, FlagState.Off)
                else:
                    pass
    """State 9"""
    return 0

def t325001110_x73():
    """State 0,1"""
    if GetEventFlag(11109511):
        """State 2"""
        SetEventFlag(10009618, FlagState.Off)
    else:
        """State 3"""
        if GetEventFlag(10009618):
            """State 4"""
            SetEventFlag(11109511, FlagState.Off)
        else:
            pass
    """State 5"""
    return 0

