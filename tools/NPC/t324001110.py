# -*- coding: utf-8 -*-
def t324001110_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t324001110_x7(flag1=3963, flag2=3961, flag3=3962, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t324001110_1000():
    """State 0,2,3"""
    assert t324001110_x35()
    """State 1"""
    EndMachine(1000)
    Quit()

def t324001110_2000():
    """State 0,2,3"""
    assert t324001110_x58()
    """State 1"""
    EndMachine(2000)
    Quit()

def t324001110_x0(actionbutton1=_, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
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
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t324001110_x1():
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

def t324001110_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t324001110_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t324001110_x4(action1=23241004):
    """State 0,1"""
    # action:23241004:"A red mark was made on the map"
    OpenGenericDialog(DialogBoxType.CenterBottom1, action1, DialogResult.Left, DialogBoxStyle.OrnateNoOptions, 1)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    return 0

def t324001110_x5(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t324001110_x21()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t324001110_x1()
    else:
        """State 4,7"""
        call = t324001110_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t324001110_x1()
    """State 9"""
    return 0

def t324001110_x6():
    """State 0,1"""
    assert t324001110_x1()
    """State 2"""
    return 0

def t324001110_x7(flag1=3963, flag2=3961, flag3=3962, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t324001110_x24(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t324001110_x23()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t324001110_x8(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t324001110_x11(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t324001110_x15(val1=val1, z1=z1)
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
            call = t324001110_x17(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t324001110_x28() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t324001110_x13(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t324001110_x9(val2=10, val3=12):
    """State 0,1"""
    call = t324001110_x19(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t324001110_x5(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t324001110_x10(flag1=3963, val2=10, val3=12):
    """State 0,8"""
    assert t324001110_x34()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t324001110_x22()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t324001110_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t324001110_x11(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t324001110_x12(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t324001110_x0(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t324001110_x12(machine1=_, val6=_):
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

def t324001110_x13(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t324001110_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t324001110_x14()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t324001110_x29()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t324001110_x14():
    """State 0,1"""
    assert t324001110_x12(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t324001110_x15(val1=5, z1=1):
    """State 0,2"""
    assert t324001110_x25()
    """State 1"""
    call = t324001110_x16()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t324001110_x27()
    """State 4"""
    return 0

def t324001110_x16():
    """State 0,1"""
    assert t324001110_x12(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t324001110_x17(val5=12):
    """State 0,1"""
    call = t324001110_x18()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t324001110_x28()
    """State 3"""
    return 0

def t324001110_x18():
    """State 0,1"""
    assert t324001110_x12(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t324001110_x19(val2=10, val3=12):
    """State 0,5"""
    assert t324001110_x34()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t324001110_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t324001110_x30()
    """Unused"""
    """State 6"""
    return 0

def t324001110_x20():
    """State 0,2"""
    call = t324001110_x12(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t324001110_x21():
    """State 0,1"""
    assert t324001110_x12(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t324001110_x22():
    """State 0,1"""
    assert t324001110_x12(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t324001110_x23():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t324001110_x24(flag1=3963, flag2=3961, flag3=3962, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t324001110_x8(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t324001110_x10(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t324001110_x9(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t324001110_x33() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t324001110_x25():
    """State 0,1"""
    assert t324001110_x26()
    """State 2"""
    return 0

def t324001110_x26():
    """State 0,1"""
    assert t324001110_x12(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t324001110_x27():
    """State 0,1"""
    call = t324001110_x12(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t324001110_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t324001110_x28():
    """State 0,1"""
    call = t324001110_x12(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t324001110_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t324001110_x29():
    """State 0,1"""
    call = t324001110_x12(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t324001110_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t324001110_x30():
    """State 0,1"""
    call = t324001110_x12(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t324001110_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t324001110_x31(text1=_, mode3=_):
    """State 0,4"""
    assert t324001110_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t324001110_x32():
    """State 0,1"""
    assert t324001110_x12(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t324001110_x33():
    """State 0,1"""
    assert t324001110_x1()
    """State 2"""
    return 0

def t324001110_x34():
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

def t324001110_x35():
    """State 0,1"""
    if GetEventFlag(3965):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t324001110_x36()
    elif GetEventFlag(3966):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t324001110_x40()
    elif GetEventFlag(3967):
        """State 5"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t324001110_x38()
    else:
        """State 2"""
        pass
    """State 6"""
    return 0

def t324001110_x36():
    """State 0,1"""
    assert t324001110_x39()
    """State 2"""
    return 0

def t324001110_x37():
    """State 0,1"""
    if not GetEventFlag(11109661):
        """State 9"""
        # talk:32401000:"What do you need? I have little time to spare."
        assert t324001110_x31(text1=32401000, mode3=1)
        """State 2"""
        ClearPreviousMenuSelection()
        ClearTalkListData()
        """State 3"""
        # action:23241000:"What do you mean, a house guest?"
        AddTalkListData(1, 23241000, -1)
        # action:23241001:"Say nothing"
        AddTalkListData(2, 23241001, -1)
        """State 4"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 12"""
            # talk:32401100:"Oh, are you aggrieved? At the notion you are but a visitant here?"
            # talk:32401101:"Then you would do well to remember the first words of grace given to you."
            # talk:32401102:"Stand before the Elden Ring, and become the Elden Lord."
            # talk:32401103:"If those words held any meaning to you..."
            # talk:32401104:"Follow the guidance of grace, lay low the shardbearers, and claim for yourself a Great Rune."
            # talk:32401105:"Do so, and the doors to the Roundtable's inner chamber will open."
            # talk:32401106:"And you will receive the wisdom of the Two Fingers."
            assert t324001110_x31(text1=32401100, mode3=1)
            """State 7"""
            SetEventFlag(11109661, FlagState.On)
        elif GetTalkListEntryResult() == 2:
            """State 13"""
            # talk:32401500:"If you haven't anything to say, I would prefer you didn't pester me for attention."
            # talk:32401501:"Try not to make a spectacle of yourself either. Or are you as irredeemably foolish as you appear?"
            assert t324001110_x31(text1=32401500, mode3=1)
        else:
            """State 6"""
            pass
    elif not GetEventFlag(11109660):
        """State 10"""
        # talk:32401200:"Once the wisdom of the Two Fingers becomes your own, I'll impart to you a proper welcome."
        # talk:32401201:"As a true member of the Roundtable."
        # talk:32401202:"I have high hopes for you."
        # talk:32401203:"I'm sick and tired of them."
        # talk:32401204:"These namby-pamby Tarnished think us no more than a shelter from the rain..."
        assert t324001110_x31(text1=32401200, mode3=1)
        """State 8"""
        SetEventFlag(11109660, FlagState.On)
    else:
        """State 11"""
        # talk:32401300:"We've spoken long enough. I have matters to attend to."
        assert t324001110_x31(text1=32401300, mode3=1)
    """State 14"""
    return 0

def t324001110_x38():
    """State 0,1"""
    assert t324001110_x50()
    """State 2"""
    return 0

def t324001110_x39():
    """State 0,1"""
    if not GetEventFlag(11109658):
        """State 4"""
        # talk:32400100:"Oh, this is a rare occasion."
        # talk:32400101:"I can't remember the last time a new Tarnished made their way to the Roundtable."
        # talk:32400102:"Very well. As your senior, I bid you welcome."
        # talk:32400103:"It is safe here. You may let down your guard."
        assert t324001110_x31(text1=32400100, mode3=1)
        """State 2"""
        SetEventFlag(11109658, FlagState.On)
    elif not GetEventFlag(11109659):
        """State 5"""
        # talk:32400200:"Allow me a word of advice, as your senior."
        # talk:32400201:"You are a mere visitor to the Roundtable, nothing more."
        # talk:32400202:"A house guest, yet to earn their keep."
        # talk:32400203:"Remember your place, newcomer."
        assert t324001110_x31(text1=32400200, mode3=1)
        """State 3"""
        SetEventFlag(11109659, FlagState.On)
    else:
        """State 6"""
        # talk:32400300:"There's nothing left to say. Be at your leisure."
        assert t324001110_x31(text1=32400300, mode3=1)
    """State 7"""
    return 0

def t324001110_x40():
    """State 0,1"""
    assert t324001110_x37()
    """State 2"""
    return 0

def t324001110_x41():
    """State 0,1"""
    if not GetEventFlag(11109660):
        """State 4"""
        # talk:32403800:"You've received the wisdom of the Two Fingers, have you not?"
        # talk:32403801:"Then I bid you welcome, as a true member of the Roundtable."
        # talk:32403802:"I am known as Gideon Ofnir."
        # talk:32403803:"As a Tarnished who wishes to stand before the Elden Ring and become Elden Lord,"
        # talk:32403804:"I am accumulating knowledge. To be all-knowing."
        # talk:32403805:"You now belong to a select group of fellows. As such, I ask that you remain constant."
        assert t324001110_x31(text1=32403800, mode3=1)
    else:
        """State 3"""
        # talk:32402000:"You've received the wisdom of the Two Fingers, have you not?"
        # talk:32402001:"Then just as promised, I bid you welcome, as a true member of the Roundtable."
        # talk:32402002:"I am known as Gideon Ofnir."
        # talk:32402003:"As a Tarnished who wishes to stand before the Elden Ring and become Elden Lord,"
        # talk:32402004:"I am accumulating knowledge. To be all-knowing."
        # talk:32402005:"You now belong to a select group of fellows. As such, I ask that you remain constant."
        assert t324001110_x31(text1=32402000, mode3=1)
    """State 2"""
    SetEventFlag(11109662, FlagState.On)
    """State 5"""
    return 0

def t324001110_x42():
    """State 0"""
    while True:
        """State 1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 6"""
        assert t324001110_x44()
        """State 7"""
        assert t324001110_x43()
        """State 8"""
        assert t324001110_x57()
        """State 16"""
        call = t324001110_x59()
        if call.Get() == 0:
            """State 3"""
            ShowShopMessage(TalkOptionsType.Regular)
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 2"""
            if GetTalkListEntryResult() == 10:
                """State 14"""
                assert t324001110_x49()
            elif GetTalkListEntryResult() == 20:
                """State 13"""
                assert t324001110_x48()
            elif GetTalkListEntryResult() == 30:
                """State 12"""
                assert t324001110_x47()
            elif (GetTalkListEntryResult() == 40 or GetTalkListEntryResult() == 41 or GetTalkListEntryResult()
                  == 42 or GetTalkListEntryResult() == 43 or GetTalkListEntryResult() == 44 or GetTalkListEntryResult()
                  == 45 or GetTalkListEntryResult() == 46 or GetTalkListEntryResult() == 47):
                """State 9"""
                assert t324001110_x45()
            elif (GetTalkListEntryResult() == 50 or GetTalkListEntryResult() == 51 or GetTalkListEntryResult()
                  == 52 or GetTalkListEntryResult() == 53 or GetTalkListEntryResult() == 54):
                """State 10"""
                assert t324001110_x55()
            elif GetTalkListEntryResult() == 60:
                """State 11"""
                assert t324001110_x46()
            elif GetTalkListEntryResult() == 70:
                """State 15"""
                assert t324001110_x56()
            else:
                """State 5"""
                Goto('L0')
            """State 4"""
            assert CheckSpecificPersonTalkHasEnded(0)
            continue
        elif call.Done():
            pass
        """State 17"""
        Label('L0')
        return 0

def t324001110_x43():
    """State 0,5"""
    if not GetEventFlag(110) and not GetEventFlag(11109558):
        """State 8,9"""
        SetEventFlag(11109668, FlagState.On)
    else:
        """State 7,32"""
        if not GetEventFlag(11109694) or not GetEventFlag(11109696) or not GetEventFlag(11109698) or not GetEventFlag(11109550):
            """State 34"""
            SetEventFlag(11109692, FlagState.On)
            """State 43"""
            if not GetEventFlag(11109694) and GetEventFlag(11109559):
                """State 33"""
                SetEventFlag(11109693, FlagState.On)
            else:
                """State 44"""
                pass
            """State 45"""
            if not GetEventFlag(11109696) and GetEventFlag(9120):
                """State 36"""
                SetEventFlag(11109695, FlagState.On)
            else:
                """State 46"""
                pass
            """State 47"""
            if not GetEventFlag(11109698) and GetEventFlag(11109560):
                """State 37"""
                SetEventFlag(11109697, FlagState.On)
            else:
                """State 48"""
                pass
            """State 49"""
            if not GetEventFlag(11109557) and GetEventFlag(9112):
                """State 38"""
                SetEventFlag(11109699, FlagState.On)
            else:
                """State 50"""
                pass
        else:
            """State 35"""
            pass
    """State 6"""
    if not GetEventFlag(110):
        """State 11,13"""
        if GetEventFlag(11109656) and not GetEventFlag(11109680):
            """State 3"""
            SetEventFlag(11109679, FlagState.On)
        else:
            """State 18"""
            pass
        """State 16"""
        # eventflag:400130:lot:101300:Haligtree Secret Medallion (Right)
        # eventflag:1051587800:lot:1051580800:Haligtree Secret Medallion (Left)
        if (GetEventFlag(400130) and not GetEventFlag(1051587800)) or (not GetEventFlag(400130) and GetEventFlag(1051587800)):
            """State 17"""
            if GetEventFlag(11109680) and not GetEventFlag(11109682):
                """State 4"""
                SetEventFlag(11109681, FlagState.On)
            elif GetEventFlag(11109682):
                """State 21"""
                SetEventFlag(11109683, FlagState.On)
            else:
                """State 23"""
                pass
        # eventflag:400130:lot:101300:Haligtree Secret Medallion (Right)
        # eventflag:1051587800:lot:1051580800:Haligtree Secret Medallion (Left)
        elif GetEventFlag(400130) and GetEventFlag(1051587800) and GetEventFlag(11109682):
            """State 20"""
            if GetEventFlag(11109682) and not GetEventFlag(11109685):
                """State 22"""
                SetEventFlag(11109684, FlagState.On)
            else:
                """State 24"""
                pass
        else:
            """State 15"""
            pass
        """State 19"""
        # eventflag:400001:lot:100010:Rold Medallion
        if not GetEventFlag(11109687) and GetEventFlag(400001) and not GetEventFlag(11109687):
            """State 25"""
            SetEventFlag(11109686, FlagState.On)
        elif not GetEventFlag(11109561) and GetEventFlag(11109687):
            """State 26"""
            SetEventFlag(11109688, FlagState.On)
        else:
            """State 27"""
            pass
    else:
        """State 10,28"""
        if not GetEventFlag(11109690):
            """State 30"""
            SetEventFlag(11109689, FlagState.On)
        elif GetEventFlag(11109690) and not GetEventFlag(11109556):
            """State 31"""
            SetEventFlag(11109691, FlagState.On)
        else:
            """State 29"""
            pass
    """State 12"""
    if (GetEventFlag(11109906) and not GetEventFlag(4228) and not GetEventFlag(4229) and not GetEventFlag(4230)
        and not GetEventFlag(11109676)):
        """State 1"""
        SetEventFlag(11109675, FlagState.On)
    elif GetEventFlag(11109923) and not GetEventFlag(11109678):
        """State 2"""
        SetEventFlag(11109677, FlagState.On)
    else:
        """State 14"""
        pass
    """State 39"""
    # goods:8164:Seluvis's Potion
    if (not GetEventFlag(11109552) and ComparePlayerInventoryNumber(ItemType.Goods, 8164, CompareType.GreaterOrEqual,
        1, False)):
        """State 41"""
        SetEventFlag(11109551, FlagState.On)
    # goods:8164:Seluvis's Potion
    elif (GetEventFlag(11109552) and ComparePlayerInventoryNumber(ItemType.Goods, 8164, CompareType.GreaterOrEqual,
          1, False) and not GetEventFlag(11109553)):
        """State 40"""
        SetEventFlag(11109555, FlagState.On)
    else:
        """State 42"""
        pass
    """State 51"""
    return 0

def t324001110_x44():
    """State 0,1"""
    SetEventFlag(11109668, FlagState.Off)
    SetEventFlag(11109675, FlagState.Off)
    SetEventFlag(11109677, FlagState.Off)
    SetEventFlag(11109679, FlagState.Off)
    SetEventFlag(11109681, FlagState.Off)
    SetEventFlag(11109683, FlagState.Off)
    SetEventFlag(11109684, FlagState.Off)
    SetEventFlag(11109686, FlagState.Off)
    SetEventFlag(11109688, FlagState.Off)
    SetEventFlag(11109689, FlagState.Off)
    SetEventFlag(11109691, FlagState.Off)
    SetEventFlag(11109692, FlagState.Off)
    SetEventFlag(11109693, FlagState.Off)
    SetEventFlag(11109695, FlagState.Off)
    SetEventFlag(11109697, FlagState.Off)
    SetEventFlag(11109699, FlagState.Off)
    SetEventFlag(11109551, FlagState.Off)
    SetEventFlag(11109555, FlagState.Off)
    """State 2"""
    return 0

def t324001110_x45():
    """State 0,1"""
    if GetTalkListEntryResult() == 40:
        """State 5"""
        # talk:32402200:"So. Godrick the Grafted, Lord of Stormveil."
        # talk:32402201:"Despite being the blood of Godfrey, first Elden Lord, he's a grotesque old fool, grasping for power."
        # talk:32402202:"His castle lies upon the cliff to Limgrave's northwest."
        # talk:32402203:"...but I suspect you know that well enough already."
        assert t324001110_x31(text1=32402200, mode3=1)
    elif GetTalkListEntryResult() == 41:
        """State 6"""
        # talk:32402300:"General Radahn, the famed Red Lion and scourge of the stars, is a ferocious warrior."
        # talk:32402301:"He fought Malenia and her rot to a standstill in the Caelid Wilds to Limgrave's east."
        # talk:32402302:"And now Caelid has been engulfed by the scarlet rot, even approaching the region is no mean feat."
        # talk:32402303:"I've heard survivors of Radahn's army are still in the wilds, staving off the rot with fire."
        # talk:32402304:"And if it's true, I suspect Radahn is still there as well, in Caelid."
        # talk:32402305:"Though I doubt he much resembles his former self anymore..."
        assert t324001110_x31(text1=32402300, mode3=1)
        """State 2"""
        SetEventFlag(11109670, FlagState.On)
    elif GetTalkListEntryResult() == 42:
        """State 7"""
        # talk:32403500:"General Radahn, the famed Red Lion and scourge of the stars, is a ferocious warrior."
        # talk:32403501:"He fought Malenia and her rot to a standstill in the Caelid Wilds to Limgrave's east."
        # talk:32403502:"And by my reckoning Radahn remains there, even now."
        # talk:32403503:"Though I doubt he much resembles his former self anymore..."
        assert t324001110_x31(text1=32403500, mode3=1)
    elif GetTalkListEntryResult() == 43:
        """State 8"""
        # talk:32402400:"Praetor Rykard is the Lord of the Volcano Manor on Mt. Gelmir."
        # talk:32402401:"He is a ruthless justiciar who commands a company of inquisitors, reviled for his serpentine demeanour."
        # talk:32402402:"The volcano, Mt. Gelmir, lies in the west of the Altus Plateau; the realm of the Erdtree."
        # talk:32402403:"It was the stage of the most appalling battle in the entirety of the Shattering."
        # talk:32402404:"Rykard has committed the grave sin of blasphemy. Marking himself as an enemy, never to be forgiven."
        assert t324001110_x31(text1=32402400, mode3=1)
    elif GetTalkListEntryResult() == 44:
        """State 9"""
        # talk:32402500:"Morgott the Grace-Given is Lord of Leyndell, the capital city."
        # talk:32402501:"It lies at the foot of the Erdtree, in the east of the Altus Plateau."
        # talk:32402502:"But the Two Fingers forbid us from venturing there."
        # talk:32402503:"Until we've acquired enough Great Runes to repair the Elden Ring."
        # talk:32402504:"Set your sights elsewhere for the time being. The Veiled Monarch can wait."
        assert t324001110_x31(text1=32402500, mode3=1)
        """State 3"""
        SetEventFlag(11109671, FlagState.On)
    elif GetTalkListEntryResult() == 45:
        """State 10"""
        # talk:32403600:"Morgott the Grace-Given is Lord of Leyndell, the capital city."
        # talk:32403601:"It lies at the foot of the Erdtree, in the east of the Altus Plateau."
        # talk:32403602:"But the Two Fingers forbid us from venturing there."
        # talk:32403603:"Until we've acquired enough Great Runes to repair the Elden Ring."
        assert t324001110_x31(text1=32403600, mode3=1)
    elif GetTalkListEntryResult() == 46:
        """State 11"""
        # talk:32402600:"The Academy of Raya Lucaria lies to Limgrave's north, towering over the mist-laden lands of Liurnia."
        # talk:32402601:"Rennala is the queen of the Carian royals, who govern the academy."
        # talk:32402602:"But Rennala herself is no demigod."
        # talk:32402603:"Her beloved, Radagon, left her to become Queen Marika's second husband, taking the title of King Consort."
        # talk:32402604:"The Great Rune dwells within the amber egg that was Radagon's gift to her."
        assert t324001110_x31(text1=32402600, mode3=1)
        """State 4"""
        SetEventFlag(11109672, FlagState.On)
    elif GetTalkListEntryResult() == 47:
        """State 12"""
        # talk:32403700:"The Academy of Raya Lucaria lies to Limgrave's north, towering over the mist-laden lands of Liurnia."
        # talk:32403701:"Rennala is the queen of the Carian royals, who govern the academy."
        # talk:32403702:"And her Great Rune dwells within the egg she so dearly clutches."
        assert t324001110_x31(text1=32403700, mode3=1)
    """State 13"""
    return 0

def t324001110_x46():
    """State 0,2"""
    if GetEventFlag(11109675):
        """State 5"""
        # talk:32404000:"I understand you've been speaking to Nepheli."
        # talk:32404001:"She is my daughter."
        # talk:32404002:"I took her in when she lost the guidance of grace."
        # talk:32404003:"Though a mere axe-wielding barbarian, her youthful credulity suited my purposes."
        # talk:32404004:"So I put her to work."
        # talk:32404005:"Do not hesitate to employ her, should her services benefit you."
        # talk:32404006:"Despite her looks, she is more than capable in the press of battle."
        assert t324001110_x31(text1=32404000, mode3=1)
        """State 1"""
        SetEventFlag(11109676, FlagState.On)
    elif GetEventFlag(11109677):
        """State 6"""
        # talk:32404100:"Ahh, you've already heard?"
        # talk:32404101:"Indeed, it seemed the whelp harboured suspicions."
        # talk:32404102:"So I had no further use for her."
        # talk:32404103:"Honestly, what's a man to do."
        # talk:32404104:"A determined plebian is more wicked than an Omen horn, quite frankly."
        # talk:32404105:"I suspect...that's just what the Queen wants."
        # talk:32404106:"A dose of ambition, to incite the Tarnished."
        assert t324001110_x31(text1=32404100, mode3=1)
        """State 4"""
        SetEventFlag(11109678, FlagState.On)
    else:
        """State 3"""
        pass
    """State 7"""
    return 0

def t324001110_x47():
    """State 0,1"""
    if GetEventFlag(11109679):
        """State 8"""
        # talk:32405000:"Oh, my apologies for that nasty business."
        # talk:32405001:"Ensha got rather ahead of himself, it seems."
        # talk:32405002:"As his master, I'd like to express my regret."
        # talk:32405003:"But now, Ensha is slain and gone."
        # talk:32405004:"Finished, forever more."
        assert t324001110_x31(text1=32405000, mode3=1)
        """State 2"""
        SetEventFlag(11109680, FlagState.On)
    elif GetEventFlag(11109681):
        """State 3"""
        # eventflag:400130:lot:101300:Haligtree Secret Medallion (Right)
        # eventflag:1051587800:lot:1051580800:Haligtree Secret Medallion (Left)
        if GetEventFlag(400130) and not GetEventFlag(1051587800):
            """State 9"""
            # talk:32405100:"Ah, yes, by way of apology,"
            # talk:32405101:"allow me to tender some advice, in regard to the half of the secret medallion you possess."
            # talk:32405102:"Find the Albinauric woman."
            # talk:32405103:"She hides in a cave to the west of the Laskyar Ruins which jut from the mist-shrouded lake of Liurnia,"
            # talk:32405104:"She knows the location of the medallion's counterpart, I am sure."
            assert t324001110_x31(text1=32405100, mode3=1)
        # eventflag:400130:lot:101300:Haligtree Secret Medallion (Right)
        # eventflag:1051587800:lot:1051580800:Haligtree Secret Medallion (Left)
        elif not GetEventFlag(400130) and GetEventFlag(1051587800):
            """State 10"""
            # talk:32405300:"Ah, yes, by way of apology,"
            # talk:32405301:"allow me to tender some advice, in regard to the half of the secret medallion you possess."
            # talk:32405302:"Find the village of the Albinaurics."
            # talk:32405303:"It lies to the southwest of Liurnia, below the Altar clifflands."
            # talk:32405304:"And some of the old village folk have hidden the secret medallion's other half somewhere."
            assert t324001110_x31(text1=32405300, mode3=1)
        """State 4"""
        SetEventFlag(11109682, FlagState.On)
    elif GetEventFlag(11109683):
        """State 5"""
        # eventflag:400130:lot:101300:Haligtree Secret Medallion (Right)
        # eventflag:1051587800:lot:1051580800:Haligtree Secret Medallion (Left)
        if GetEventFlag(400130) and not GetEventFlag(1051587800):
            """State 11"""
            # talk:32405200:"Find the Albinauric woman."
            # talk:32405201:"She hides in a cave to the west of the Laskyar Ruins which jut from the mist-shrouded lake of Liurnia,"
            # talk:32405202:"She knows the location of the medallion's counterpart, I am sure."
            assert t324001110_x31(text1=32405200, mode3=1)
        # eventflag:400130:lot:101300:Haligtree Secret Medallion (Right)
        # eventflag:1051587800:lot:1051580800:Haligtree Secret Medallion (Left)
        elif not GetEventFlag(400130) and GetEventFlag(1051587800):
            """State 12"""
            # talk:32405400:"Find the village of the Albinaurics."
            # talk:32405401:"It lies to the southwest of Liurnia, below the Altar clifflands."
            # talk:32405402:"Some of the old village folk have hidden the secret medallion's other half somewhere. "
            assert t324001110_x31(text1=32405400, mode3=1)
    elif GetEventFlag(11109684):
        """State 13"""
        # talk:32407000:"Ahh, I see you've laid your hands on the other secret medallion."
        # talk:32407001:"I'm glad to see my counsel has borne fruit, but the honour of the deed is yours alone."
        # talk:32407002:"You've made more of yourself than Ensha has..."
        # talk:32407003:"Now, more importantly, both secret medallions are in your hands."
        # talk:32407004:"I suppose you'd like to know then? What awaits you on the path ahead?"
        # talk:32407005:"Me too, my friend, me too. I wait with baited breath."
        assert t324001110_x31(text1=32407000, mode3=1)
        """State 7"""
        SetEventFlag(11109685, FlagState.On)
    else:
        """State 6"""
        pass
    """State 14"""
    return 0

def t324001110_x48():
    """State 0,2"""
    if GetEventFlag(11109686):
        """State 7"""
        # talk:32406000:"Ahh, I know already. You're after it too, aren't you."
        # talk:32406001:"To pass the impenetrable thorns, you seek the forge of the flame of ruin, in the snowy mountaintops of the giants."
        # talk:32406002:"Then you need to reach the Grand Lift of Rold, beyond the forbidden region."
        assert t324001110_x31(text1=32406000, mode3=1)
        """State 1"""
        SetEventFlag(11109687, FlagState.On)
        """State 10"""
        # action:23241004:"A red mark was made on the map"
        assert t324001110_x4(action1=23241004)
        """State 9"""
        # talk:32406010:"Hah, no need to pay me for that gift."
        # talk:32406011:"All my knowledge is for the sake of guidance."
        # talk:32406012:"That a Tarnished might stand before the Elden Ring, and become Elden Lord."
        # talk:32406013:"It doesn't have to be me, my fellow."
        assert t324001110_x31(text1=32406010, mode3=1)
    elif GetEventFlag(11109688):
        """State 4"""
        if not GetEventFlag(11009252):
            """State 5,8"""
            # talk:32406100:"If you're heading to the forge of the flame of ruin, in the snowy mountaintops of the giants."
            # talk:32406101:"You'll need to find the Grand Lift of Rold, beyond the forbidden region."
            # talk:32406102:"I marked your map with its location."
            # talk:32406103:"Go, if you would. Take no heed of "cardinal sin"."
            # talk:32406104:"The Two Fingers lost their purpose a long, long time ago."
            assert t324001110_x31(text1=32406100, mode3=1)
        else:
            """State 6,11"""
            # talk:32406200:"If you're heading to the forge of the flame of ruin, in the snowy mountaintops of the giants."
            # talk:32406201:"You'll need to find the Grand Lift of Rold, beyond the forbidden region."
            # talk:32406202:"Go, if you would. Take no heed of "cardinal sin"."
            # talk:32406203:"The Two Fingers lost their purpose a long, long time ago."
            assert t324001110_x31(text1=32406200, mode3=1)
    else:
        """State 3"""
        pass
    """State 12"""
    return 0

def t324001110_x49():
    """State 0,2"""
    if GetEventFlag(11109689):
        """State 5"""
        # talk:32407800:"I'll stay at the Roundtable, for a time."
        # talk:32407801:"I must learn all that can be taken from this place,"
        # talk:32407802:"and sear it into my memory."
        # talk:32407803:"How could I call myself the All-Knowing, if I did any less?"
        assert t324001110_x31(text1=32407800, mode3=1)
        """State 1"""
        SetEventFlag(11109690, FlagState.On)
    elif GetEventFlag(11109691):
        """State 6"""
        # talk:32407900:"The pursuit of knowledge is without end, for knowledge is never a thing complete."
        # talk:32407901:"Thus, I maintain the mantle of All-Knowing."
        # talk:32407902:"Perhaps the same could be said of guidance."
        # talk:32407903:"Who's to say whether we'll remain who we are, once the fight is finished?"
        # talk:32407904:"What do you think, as one who aspires to become Elden Lord?"
        assert t324001110_x31(text1=32407900, mode3=1)
        """State 4"""
        SetEventFlag(11109556, FlagState.On)
    else:
        """State 3"""
        pass
    """State 7"""
    return 0

def t324001110_x50():
    """State 0,3"""
    if not GetEventFlag(110):
        """State 1"""
        if not GetEventFlag(11109662):
            """State 5"""
            assert t324001110_x41()
            Goto('L1')
        else:
            """State 2"""
            if GetEventFlag(4229) and not GetEventFlag(11109667):
                """State 10"""
                assert t324001110_x54()
            elif not GetEventFlag(11109558):
                """State 7"""
                assert t324001110_x52()
            else:
                """State 8"""
                assert t324001110_x51()
            """State 6"""
            assert t324001110_x42()
            Goto('L1')
        """State 11"""
        Label('L0')
        assert t324001110_x42()
    else:
        """State 4"""
        if not GetEventFlag(11109666):
            """State 9"""
            assert t324001110_x53()
            Goto('L0')
        elif GetEventFlag(4229) and not GetEventFlag(11109667):
            """State 13"""
            assert t324001110_x54()
            Goto('L0')
        else:
            """State 12"""
            assert t324001110_x51()
            Goto('L0')
    """State 14"""
    Label('L1')
    return 0

def t324001110_x51():
    """State 0,1"""
    if not GetEventFlag(11102782):
        """State 3"""
        # talk:32403000:"Ah, you. What is it?"
        assert t324001110_x31(text1=32403000, mode3=1)
    else:
        """State 4"""
        # talk:32403100:"Well...what is it now?"
        assert t324001110_x31(text1=32403100, mode3=1)
    """State 2"""
    SetEventFlag(11102782, FlagState.On)
    """State 5"""
    return 0

def t324001110_x52():
    """State 0,2"""
    if not GetEventFlag(11109664):
        """State 5"""
        # talk:32402100:"You'll be after more Great Runes, now eh?"
        # talk:32402101:"Then as your fellow, allow me to divulge a little knowledge."
        # talk:32402102:"The inheritors of the Great Runes; the shardbearers."
        # talk:32402103:"We of the Roundtable know the location of five of them, including the one you defeated."
        # talk:32402104:"Godrick the Grafted, Lord of Stormveil."
        # talk:32402105:"General Radahn, who fought Malenia and her rot to a standstill in the Caelid Wilds."
        # talk:32402106:"Praetor Rykard, Lord of the Volcano Manor of Mt. Gelmir."
        # talk:32402107:"Morgott the Grace-Given, Veiled Monarch and Lord of Leyndell."
        # talk:32402108:"And Rennala, Queen of the Full Moon, ruler of Raya Lucaria's Academy."
        # talk:32402109:"...You'll still be after more Great Runes, won't you?"
        assert t324001110_x31(text1=32402100, mode3=1)
        """State 1"""
        SetEventFlag(11109664, FlagState.On)
        """State 4"""
        SetEventFlag(11102782, FlagState.On)
    elif GetEventFlag(182) and not GetEventFlag(11109665):
        """State 6"""
        # talk:32403200:"Well. I see you've found another Great Rune."
        # talk:32403201:"Wonderful. You are a worthy fellow Tarnished, indeed."
        # talk:32403202:"Make the journey."
        # talk:32403203:"To the capital Leyndell, that lies to the east of the Altus Plateau, at the foot of the Erdtree."
        # talk:32403204:"The Two Fingers will deny your passage no longer."
        # talk:32403205:"You may be our best hope. Find your way to the Elden Ring."
        # talk:32403206:"For we are Tarnished. And we must answer the call of grace."
        assert t324001110_x31(text1=32403200, mode3=1)
        """State 3"""
        SetEventFlag(11109665, FlagState.On)
    elif GetEventFlag(11109665):
        """State 8"""
        # talk:32403300:"Journey to the capital Leyndell, to the east of the Altus Plateau, at the foot of the Erdtree."
        # talk:32403301:"The Two Fingers will deny your passage no longer."
        # talk:32403302:"You may be our best hope. Find your way to the Elden Ring."
        assert t324001110_x31(text1=32403300, mode3=1)
    else:
        """State 7"""
        assert t324001110_x51()
    """State 9"""
    return 0

def t324001110_x53():
    """State 0,3"""
    # talk:32407700:"You...burned the Erdtree, didn't you?"
    # talk:32407701:"Then the Roundtable is soon to follow."
    # talk:32407702:"Ah, no need to fret about that."
    # talk:32407703:"The Roundtable Hold served to put a Tarnished upon the throne of Elden Lord."
    # talk:32407704:"And if the Erdtree needed to burn for that to happen,"
    # talk:32407705:"then the Roundtable must go, as well."
    assert t324001110_x31(text1=32407700, mode3=1)
    """State 1"""
    SetEventFlag(11109666, FlagState.On)
    """State 2"""
    SetEventFlag(11102782, FlagState.On)
    """State 4"""
    return 0

def t324001110_x54():
    """State 0,3"""
    # talk:32404500:"I hear you helped get the girl back on her feet."
    # talk:32404501:"Though I'm not her foster father anymore, I'd still like to thank you."
    # talk:32404502:"Sorry. For the time you had to waste."
    assert t324001110_x31(text1=32404500, mode3=1)
    """State 1"""
    SetEventFlag(11109667, FlagState.On)
    """State 2"""
    SetEventFlag(11102782, FlagState.On)
    """State 4"""
    return 0

def t324001110_x55():
    """State 0,1"""
    if GetTalkListEntryResult() == 50:
        """State 8"""
        # talk:32402700:"There are four more demigods yet to be located."
        # talk:32402701:"Miquella of the Haligtree, the Unalloyed."
        # talk:32402702:"His twin, Malenia, the undefeated swordswoman."
        # talk:32402703:"Lunar Princess Ranni, daughter to Rennala."
        # talk:32402704:"And the one only known as the Lord of Blood."
        # talk:32402705:"Ranni is said to have cast aside her Great Rune,"
        # talk:32402706:"so here at the Hold, we seek the whereabouts of the remaining three shardbearers."
        # talk:32402707:"If you should learn anything of these matters,"
        # talk:32402708:"I'll trade your findings for a hidden treasure, or a long-lost rite, known only to me."
        # talk:32402709:"We both desire to stand before the Elden Ring, and become Elden Lord."
        # talk:32402710:"As such, I hope we are compelled to work together."
        assert t324001110_x31(text1=32402700, mode3=1)
    elif GetTalkListEntryResult() == 51:
        """State 9"""
        # talk:32407100:"Ahh, so the secret medallions led you to the land of the Haligtree?"
        # talk:32407101:"I'd expect to find Malenia there. She who fought Radahn to a standstill."
        # talk:32407102:"Well, if the scarlet rot hasn't eaten her away completely."
        # talk:32407103:"But...with the Haligtree as it is..."
        # talk:32407104:"I suppose Miquella must already be..."
        assert t324001110_x31(text1=32407100, mode3=1)
        """State 14"""
        # talk:32407210:"Ah, my apologies. Lost myself, for a moment there."
        # talk:32407211:"The information you've shared is of great value. As promised, your reward:"
        # talk:32407212:"A secret rite known only to me."
        # talk:32407213:"You are a true fellow. All I ask is that you remain constant."
        assert t324001110_x31(text1=32407210, mode3=1)
        """State 2"""
        SetEventFlag(11109694, FlagState.On)
        """State 15"""
        # lot:102820:Black Flame's Protection
        assert t324001110_x3(lot1=102820)
    elif GetTalkListEntryResult() == 52:
        """State 10"""
        # talk:32407300:"So. The Haligtree, now but a husk..."
        # talk:32407301:"I heard speculation Miquella embedded himself in the Haligtree,"
        # talk:32407302:"but before he could finish, someone cut the tree open and absconded with his infant form."
        # talk:32407303:"Indeed, it seems those words held weight."
        # talk:32407304:"How vexing. That the All-knowing didn't have the full story..."
        # talk:32407305:"Perhaps the Queen's sorrow was justified..."
        assert t324001110_x31(text1=32407300, mode3=1)
        """State 19"""
        # talk:32407210:"Ah, my apologies. Lost myself, for a moment there."
        # talk:32407211:"The information you've shared is of great value. As promised, your reward:"
        # talk:32407212:"A secret rite known only to me."
        # talk:32407213:"You are a true fellow. All I ask is that you remain constant."
        assert t324001110_x31(text1=32407210, mode3=1)
        """State 3"""
        SetEventFlag(11109696, FlagState.On)
        """State 16"""
        # lot:102830:Lord's Divine Fortification
        assert t324001110_x3(lot1=102830)
    elif GetTalkListEntryResult() == 53:
        """State 11"""
        # talk:32407400:"Oh, so that's where the so-called Lord of Blood was hiding himself eh."
        # talk:32407401:"A fitting little squat for that deluded maniac to bleat about the revival of his precious dynasty,\nwhile he turns our fellow Tarnished into Bloody Fingers."
        # talk:32407402:"Let him stay there. That way, his delusions will remain as they are - distant and unattainable."
        # talk:32407403:"But perhaps it's worth looking into..."
        # talk:32407404:"If what I've heard is right, then maybe..."
        assert t324001110_x31(text1=32407400, mode3=1)
        """State 20"""
        # talk:32407220:"Ah, my apologies. Lost myself, for a moment there."
        # talk:32407221:"The information you've shared is of great value. As promised, your reward:"
        # talk:32407222:"And it is a wondrous thing indeed."
        # talk:32407223:"You are a true fellow. All I ask is that you remain constant."
        assert t324001110_x31(text1=32407220, mode3=1)
        """State 4"""
        SetEventFlag(11109698, FlagState.On)
        """State 17"""
        # lot:102840:Fevor's Cookbook [3]
        assert t324001110_x3(lot1=102840)
    elif GetTalkListEntryResult() == 54:
        """State 7"""
        if not GetEventFlag(11109550):
            """State 12"""
            # talk:32407500:"Ahh, I see! So Miquella was with the Lord of Blood after all!"
            # talk:32407501:"That is some fine intelligence indeed!"
            # talk:32407502:"With it, the final clue has been brought into the light."
            # talk:32407503:"One of the last few pieces the Roundtable-- I need, to put everything together."
            # talk:32407504:"As promised, allow me to impart to you"
            # talk:32407505:"the last of the secret rites known only to me."
            assert t324001110_x31(text1=32407500, mode3=1)
            """State 5"""
            SetEventFlag(11109550, FlagState.On)
            """State 18"""
            # lot:102850:Law of Causality
            assert t324001110_x3(lot1=102850)
        else:
            """State 13"""
            # talk:32407600:"Well, I wonder what comes next..."
            # talk:32407601:"If he continues his slumber within the cocoon, all would be well."
            # talk:32407602:"But perhaps it would be safer to destroy it."
            # talk:32407603:"Miquella is the one thing that remains a mystery to me..."
            assert t324001110_x31(text1=32407600, mode3=1)
            """State 6"""
            SetEventFlag(11109557, FlagState.On)
    """State 21"""
    return 0

def t324001110_x56():
    """State 0,2"""
    if GetEventFlag(11109551):
        """State 14"""
        # talk:32404200:"Is that potion what I think it is?"
        # talk:32404201:"Bloody Seluvis. I suppose he's up to something again."
        # talk:32404202:"Oh, I won't interfere. You go ahead and do what you must."
        # talk:32404203:"The Roundtable has no code to speak of."
        # talk:32404204:"But, I ask you this. Are you really going to do the bidding of that twisted dolly botherer?"
        # talk:32404205:"Or would you rather hand that potion to me, and see if we can't get one over on the bastard?"
        assert t324001110_x31(text1=32404200, mode3=1)
        """State 1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 5"""
        # action:23241002:"Hand over Seluvis's Potion"
        AddTalkListData(1, 23241002, -1)
        # action:23241003:"Don't hand it over"
        AddTalkListData(2, 23241003, -1)
        """State 7"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 6"""
        if GetTalkListEntryResult() == 1:
            """State 16"""
            # talk:32404300:"Good. I'll dispose of the potion myself."
            # talk:32404301:"You go and see Seluvis, but don't give anything away."
            # talk:32404302:"Just tell him that you tricked your mark into drinking the potion as planned."
            # talk:32404303:"Despite knowing next to bloody nothing, he's so far up his own arse he won't suspect a thing."
            # talk:32404304:"His inevitable display of arrogance will certainly be a sight to behold."
            assert t324001110_x31(text1=32404300, mode3=1)
            """State 10"""
            SetEventFlag(11109552, FlagState.On)
            """State 9"""
            SetEventFlag(11109553, FlagState.On)
            """State 8"""
            # goods:8164:Seluvis's Potion
            PlayerEquipmentQuantityChange(ItemType.Goods, 8164, -1)
        else:
            """State 12"""
            if GetEventFlag(11109678):
                """State 17"""
                # talk:32404400:"Well, I won't force you."
                # talk:32404401:"But I think your plan would be a dreadful waste."
                # talk:32404402:"She's not herself right now, and though I have no need of her, she still has potential."
                # talk:32404403:"Certainly more value than she'd have as a bloody puppet."
                assert t324001110_x31(text1=32404400, mode3=0)
            else:
                """State 18"""
                # talk:32404600:"Well, I won't force you."
                # talk:32404601:"If you want to do that dolly botherer's bidding, that's up to you."
                # talk:32404602:"Not that I could fathom why you'd want to..."
                assert t324001110_x31(text1=32404600, mode3=1)
            """State 13"""
            SetEventFlag(11109552, FlagState.On)
    elif GetEventFlag(11109555):
        """State 15"""
        # talk:32404300:"Good. I'll dispose of the potion myself."
        # talk:32404301:"You go and see Seluvis, but don't give anything away."
        # talk:32404302:"Just tell him that you tricked your mark into drinking the potion as planned."
        # talk:32404303:"Despite knowing next to bloody nothing, he's so far up his own arse he won't suspect a thing."
        # talk:32404304:"His inevitable display of arrogance will certainly be a sight to behold."
        assert t324001110_x31(text1=32404300, mode3=1)
        """State 11"""
        SetEventFlag(11109553, FlagState.On)
        """State 4"""
        # goods:8164:Seluvis's Potion
        PlayerEquipmentQuantityChange(ItemType.Goods, 8164, -1)
    else:
        """State 3"""
        pass
    """State 19"""
    return 0

def t324001110_x57():
    """State 0,6"""
    # action:23240025:"Talk"
    AddTalkListDataIf(GetEventFlag(11109689), 10, 23240025, -1)
    # action:23240026:"Talk"
    AddTalkListDataIf(GetEventFlag(11109691), 10, 23240026, -1)
    """State 5"""
    # action:23240023:"Talk"
    AddTalkListDataIf(GetEventFlag(11109686), 20, 23240023, -1)
    # action:23240024:"Where should I go?"
    AddTalkListDataIf(GetEventFlag(11109688), 20, 23240024, -1)
    """State 4"""
    # action:23240009:"About Ensha"
    AddTalkListDataIf(GetEventFlag(11109679), 30, 23240009, -1)
    # action:23240010:"About Ensha"
    AddTalkListDataIf(GetEventFlag(11109681), 30, 23240010, -1)
    # action:23240021:"About the secret medallions"
    AddTalkListDataIf(GetEventFlag(11109683), 30, 23240021, -1)
    # action:23240022:"The secret medallions are reunited"
    AddTalkListDataIf(GetEventFlag(11109684), 30, 23240022, -1)
    """State 1"""
    # action:23240012:"About Godrick"
    AddTalkListDataIf(GetEventFlag(11109668), 40, 23240012, -1)
    # action:23240013:"About Radahn"
    AddTalkListDataIf(GetEventFlag(11109668) and not GetEventFlag(11109670), 41, 23240013, -1)
    # action:23240018:"About Radahn"
    AddTalkListDataIf(GetEventFlag(11109668) and GetEventFlag(11109670), 42, 23240018, -1)
    # action:23240014:"About Rykard"
    AddTalkListDataIf(GetEventFlag(11109668), 43, 23240014, -1)
    # action:23240015:"About Morgott"
    AddTalkListDataIf(GetEventFlag(11109668) and not GetEventFlag(11109671), 44, 23240015, -1)
    # action:23240015:"About Morgott"
    AddTalkListDataIf(GetEventFlag(11109668) and GetEventFlag(11109671), 45, 23240015, -1)
    # action:23240016:"About Rennala"
    AddTalkListDataIf(GetEventFlag(11109668) and not GetEventFlag(11109672), 46, 23240016, -1)
    # action:23240020:"About Rennala"
    AddTalkListDataIf(GetEventFlag(11109668) and GetEventFlag(11109672), 47, 23240020, -1)
    """State 7"""
    # action:23240017:"Unlocated demigods"
    AddTalkListDataIf(GetEventFlag(11109692), 50, 23240017, -1)
    # action:23240027:"Using the secret medallions"
    AddTalkListDataIf(GetEventFlag(11109693), 51, 23240027, -1)
    # action:23240028:"About the Haligtree roots"
    AddTalkListDataIf(GetEventFlag(11109695), 52, 23240028, -1)
    # action:23240029:"Mohgwyn Palace"
    AddTalkListDataIf(GetEventFlag(11109697), 53, 23240029, -1)
    # action:23240030:"About the Lord of Blood's cocoon"
    AddTalkListDataIf(GetEventFlag(11109699), 54, 23240030, -1)
    """State 2"""
    # action:23240007:"About Nepheli"
    AddTalkListDataIf(GetEventFlag(11109675), 60, 23240007, -1)
    # action:23240008:"Nepheli's despair"
    AddTalkListDataIf(GetEventFlag(11109677), 60, 23240008, -1)
    """State 8"""
    # action:23240031:"Show him Seluvis's Potion"
    AddTalkListDataIf(GetEventFlag(11109551), 70, 23240031, -1)
    # action:23240032:"Give Gideon Seluvis's Potion"
    AddTalkListDataIf(GetEventFlag(11109555), 70, 23240032, -1)
    """State 3"""
    # action:20000009:"Leave"
    AddTalkListData(99, 20000009, -1)
    """State 9"""
    return 0

def t324001110_x58():
    """State 0,1"""
    if GetEventFlag(3965):
        """State 3"""
        # actionbutton:6000:"Talk"
        assert (t324001110_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=6000))
    else:
        """State 2"""
        # actionbutton:6490:"Talk"
        assert (t324001110_x0(actionbutton1=6490, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=6000))
    """State 4"""
    return 0

def t324001110_x59():
    """State 0,1"""
    if (not GetEventFlag(11109668) and not GetEventFlag(11109675) and not GetEventFlag(11109677) and not GetEventFlag(11109679)
        and not GetEventFlag(11109681) and not GetEventFlag(11109683) and not GetEventFlag(11109684) and not GetEventFlag(11109686)
        and not GetEventFlag(11109688)):
        """State 4"""
        if (not GetEventFlag(11109689) and not GetEventFlag(11109691) and not GetEventFlag(11109692) and not GetEventFlag(11109693)
            and not GetEventFlag(11109695) and not GetEventFlag(11109697) and not GetEventFlag(11109699) and not
            GetEventFlag(11109551) and not GetEventFlag(11109555)):
            """State 3,6"""
            return 1
        else:
            pass
    else:
        pass
    """State 2,5"""
    return 0

