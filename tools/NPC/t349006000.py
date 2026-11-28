# -*- coding: utf-8 -*-
def t349006000_1():
    """State 0,1"""
    SetUpdateDistance(50)
    """State 2"""
    # actionbutton:6000:"Talk"
    t349006000_x6(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=26, val5=26, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t349006000_1000():
    """State 0,2,3"""
    assert t349006000_x38()
    """State 1"""
    EndMachine(1000)
    Quit()

def t349006000_1103():
    """State 0,2,3"""
    assert t349006000_x39()
    """State 1"""
    EndMachine(1103)
    Quit()

def t349006000_2000():
    """State 0,2,3"""
    assert t349006000_x40()
    """State 1"""
    EndMachine(2000)
    Quit()

def t349006000_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag4=6000):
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

def t349006000_x1():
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

def t349006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t349006000_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t349006000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t349006000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t349006000_x1()
    else:
        """State 4,7"""
        call = t349006000_x35()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t349006000_x1()
    """State 9"""
    return 0

def t349006000_x5():
    """State 0,1"""
    assert t349006000_x1()
    """State 2"""
    return 0

def t349006000_x6(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=26, val5=26, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t349006000_x23(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t349006000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t349006000_x7(val1=5, val2=10, val3=12, val4=26, val5=26, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t349006000_x10(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t349006000_x14(val1=val1, z1=z1)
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
            call = t349006000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t349006000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t349006000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t349006000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t349006000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t349006000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t349006000_x9(flag1=6000, val2=10, val3=12):
    """State 0,8"""
    assert t349006000_x37()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t349006000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t349006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t349006000_x10(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t349006000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t349006000_x0(actionbutton1=actionbutton1, flag5=flag5, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t349006000_x11(machine1=_, val6=_):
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

def t349006000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t349006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t349006000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t349006000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t349006000_x13():
    """State 0,1"""
    assert t349006000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t349006000_x14(val1=5, z1=1):
    """State 0,2"""
    assert t349006000_x24()
    """State 1"""
    call = t349006000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t349006000_x26()
    """State 4"""
    return 0

def t349006000_x15():
    """State 0,1"""
    assert t349006000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t349006000_x16(val5=26):
    """State 0,1"""
    call = t349006000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t349006000_x27()
    """State 3"""
    return 0

def t349006000_x17():
    """State 0,1"""
    assert t349006000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t349006000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t349006000_x37()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t349006000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t349006000_x29()
    """Unused"""
    """State 6"""
    return 0

def t349006000_x19():
    """State 0,2"""
    call = t349006000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t349006000_x20():
    """State 0,1"""
    assert t349006000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t349006000_x21():
    """State 0,1"""
    assert t349006000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t349006000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t349006000_x23(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=26, val5=26, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t349006000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t349006000_x9(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t349006000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t349006000_x36() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t349006000_x24():
    """State 0,1"""
    assert t349006000_x25()
    """State 2"""
    return 0

def t349006000_x25():
    """State 0,1"""
    assert t349006000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t349006000_x26():
    """State 0,1"""
    call = t349006000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t349006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t349006000_x27():
    """State 0,1"""
    call = t349006000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t349006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t349006000_x28():
    """State 0,1"""
    call = t349006000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t349006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t349006000_x29():
    """State 0,1"""
    call = t349006000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t349006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t349006000_x30(text4=_, flag10=_, mode6=1):
    """State 0,5"""
    assert t349006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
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

def t349006000_x31(text3=_, mode5=1):
    """State 0,4"""
    assert t349006000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t349006000_x32(text2=34980300, flag9=1050389203, mode4=1):
    """State 0,5"""
    assert t349006000_x34() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 1"""
    # talk:34980300:"We shall meet again, you and I."
    # talk:34980301:"There are countless pests to choose from."
    TalkToPlayer(text2, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t349006000_x33(text1=_, mode3=1):
    """State 0,4"""
    assert t349006000_x34() and CheckSpecificPersonTalkHasEnded(0)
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

def t349006000_x34():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t349006000_x35():
    """State 0,1"""
    assert t349006000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t349006000_x36():
    """State 0,1"""
    assert t349006000_x1()
    """State 2"""
    return 0

def t349006000_x37():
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

def t349006000_x38():
    """State 0,3"""
    SetEventFlag(1050389209, FlagState.Off)
    """State 1"""
    if GetEventFlag(4165):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t349006000_x44()
    elif GetEventFlag(4166):
        """State 5"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t349006000_x45()
    elif GetEventFlag(4167):
        """State 6"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t349006000_x48()
    elif GetEventFlag(4168):
        """State 7"""
        def WhilePaused():
            RequestAnimationIf(not GetEventFlag(1050382704) and not GetEventFlag(1050389230), 90305, -1)
            RequestAnimationIf(GetEventFlag(1050389230), 90300, -1)
        assert t349006000_x52()
    elif GetEventFlag(4169):
        """State 8"""
        assert t349006000_x70()
    elif GetEventFlag(4170):
        """State 9"""
        assert t349006000_x72()
    else:
        """State 2"""
        pass
    """State 10"""
    return 0

def t349006000_x39():
    """State 0,2"""
    if not GetEventFlag(4169) and not GetEventFlag(4170):
        """State 1"""
        if not GetEventFlag(1050389203):
            """State 3"""
            # talk:34980300:"We shall meet again, you and I."
            # talk:34980301:"There are countless pests to choose from."
            assert t349006000_x32(text2=34980300, flag9=1050389203, mode4=1)
        else:
            """State 4"""
            # talk:34980400:"We shall meet again."
            # talk:34980401:"As many times as it takes. For you to understand."
            assert t349006000_x33(text1=34980400, mode3=1)
    else:
        pass
    """State 5"""
    return 0

def t349006000_x40():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(4168):
            """State 5"""
            call = t349006000_x69()
            if call.Done():
                break
            elif GetEventFlag(4163):
                """State 3"""
                assert not GetEventFlag(4163)
        else:
            """State 4"""
            # actionbutton:6000:"Talk"
            call = t349006000_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                                 flag4=6000)
            if call.Done():
                break
            elif GetEventFlag(4163):
                """State 2"""
                assert not GetEventFlag(4163)
    """State 6"""
    return 0

def t349006000_x41():
    """State 0,8"""
    if not GetEventFlag(1050389205):
        """State 1"""
        if not GetEventFlag(1050389206):
            """State 12"""
            # talk:34900100:"Oh, a pleasure to see you, a pleasure indeed."
            # talk:34900101:"I am Gowry. A great sage, in my day, anyway."
            # talk:34900102:"I'd hoped to ask a favour, when one of your ilk came along."
            # talk:34900103:"A strapping young Tarnished, able to cross the scarlet swamp of Aeonia."
            # talk:34900104:"Don't fret, I'll provide fine recompense."
            # talk:34900105:"Should you accept…"
            # talk:34900106:"I will teach you the secret of Sellia, the town you see there."
            assert t349006000_x31(text3=34900100, mode5=1)
        else:
            """State 13"""
            # talk:34901400:"Ah, changed your mind, have you?"
            # talk:34901401:"If you are willing to undertake my request,"
            # talk:34901402:"I'll gladly share with you the secret of Sellia, the town yonder."
            assert t349006000_x31(text3=34901400, mode5=1)
        """State 2"""
        ClearPreviousMenuSelection()
        ClearTalkListData()
        """State 3"""
        # action:23491000:"Hear the request"
        AddTalkListData(1, 23491000, -1)
        # action:23491001:"Refuse"
        AddTalkListData(2, 23491001, -1)
        """State 4"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 15"""
            # talk:34901000:"Ah, then you're willing to lend a hand, are you?"
            # talk:34901001:"I need your help to heal a certain young girl."
            # talk:34901002:"Her name is Millicent. You will find her beyond Sellia,"
            # talk:34901003:"resting at the church atop the cliff, stricken by the rotting sickness."
            assert t349006000_x31(text3=34901000, mode5=1)
            """State 6"""
            SetEventFlag(1050389205, FlagState.On)
        elif GetTalkListEntryResult() == 2:
            """State 16"""
            # talk:34901300:"Ah, my apologies. I rather got ahead of myself, didn't I."
            # talk:34901301:"Well, no matter. I'm accustomed to waiting."
            # talk:34901302:"But if you should decide to hear my offer, whenever that may be,"
            # talk:34901303:"do come and speak with me again."
            # talk:34901304:"I'll wait as long as it takes."
            assert t349006000_x31(text3=34901300, mode5=1)
            """State 7"""
            SetEventFlag(1050389206, FlagState.On)
        else:
            """State 9"""
            pass
    else:
        """State 10"""
        if not GetEventFlag(1050389208):
            """State 17"""
            # talk:34901100:"The rotting sickness that afflicts Millicent has no cure."
            # talk:34901101:"When the Erdtree flourished, even the demigods could not stave off its effects, despite their nigh godhood."
            # talk:34901102:"But Millicent's suffering can be ameliorated."
            # talk:34901103:"For this, you are to find a certain needle."
            # talk:34901104:"Seek the deep scarlet swamp of Aeonia, outside Sellia's bounds."
            # talk:34901105:"The needle, made from unalloyed gold, is lost somewhere there."
            assert t349006000_x31(text3=34901100, mode5=1)
            """State 11"""
            SetEventFlag(1050389208, FlagState.On)
        else:
            """State 14"""
            # talk:34901200:"First, you must find the unalloyed gold needle."
            # talk:34901201:"It's hidden somewhere in the deep scarlet swamp of Aeonia."
            # talk:34901202:"Then I will tell you, as promised."
            # talk:34901203:"The secret of the town of Sellia."
            assert t349006000_x31(text3=34901200, mode5=1)
    """State 18"""
    return 0

def t349006000_x42():
    """State 0,1"""
    if not GetEventFlag(1050389207):
        """State 4"""
        # talk:34902000:"Ohh, you've found the unalloyed gold needle."
        # talk:34902001:"As promised, I've detailed the secret of Sellia right here."
        # talk:34902002:"Go on, it's yours."
        assert t349006000_x31(text3=34902000, mode5=1)
        """State 3"""
        SetEventFlag(1050389207, FlagState.On)
        """State 2"""
        # goods:8975:Unalloyed Gold Needle
        PlayerEquipmentQuantityChange(ItemType.Goods, 8975, -1)
        """State 7"""
        # lot:103110:Sellia's Secret
        assert t349006000_x3(lot1=103110)
        """State 6"""
        # talk:34902013:"Now, let me have a look at the needle."
        # talk:34902014:"Hmm."
        # talk:34902015:"Hmmmm."
        # talk:34902016:"Well, well, this is a marvel indeed."
        # talk:34902017:"The work of a true artisan…a meticulous, bold craftsman who grasps the essence of life."
        # talk:34902018:"Can you give me some time with this?"
        # talk:34902019:"As well made as it is, it won't be much use snapped in half, will it."
        assert t349006000_x31(text3=34902013, mode5=1)
    else:
        """State 5"""
        # talk:34902300:"Can you give me some time with this?"
        # talk:34902301:"As well made as it is, it won't be much use snapped in half, will it."
        assert t349006000_x31(text3=34902300, mode5=1)
    """State 8"""
    return 0

def t349006000_x43():
    """State 0,1"""
    if GetEventFlag(1050382702) and not GetEventFlag(1050382703):
        """State 2"""
        SetEventFlag(1050382703, FlagState.On)
        """State 3"""
        # talk:34908000:"Have you taken the lesson, now?"
        # talk:34908001:"Killing me is but an exercise in futility."
        # talk:34908002:"All is well, provided you understand."
        # talk:34908003:"Let's just pretend it never happened, shall we?"
        assert t349006000_x31(text3=34908000, mode5=1)
        """State 5"""
        return 1
    else:
        """State 4"""
        return 0

def t349006000_x44():
    """State 0,4"""
    call = t349006000_x43()
    if call.Get() == 0:
        """State 1"""
        # goods:8975:Unalloyed Gold Needle
        if (not GetEventFlag(1050389205) or (not GetEventFlag(1050389207) and ComparePlayerInventoryNumber(ItemType.Goods,
            8975, CompareType.Equal, 0, False))):
            """State 2"""
            assert t349006000_x41()
        else:
            """State 3"""
            assert t349006000_x42()
    elif call.Done():
        pass
    """State 5"""
    return 0

def t349006000_x45():
    """State 0,2"""
    call = t349006000_x43()
    if call.Get() == 0:
        """State 1"""
        assert t349006000_x46()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t349006000_x46():
    """State 0,1"""
    if not GetEventFlag(1050389210):
        """State 4"""
        # talk:34902100:"I have awaited your return."
        # talk:34902101:"The needle is repaired. Now it will forestall the rotting sickness, I'm sure."
        # talk:34902102:"Will you give it to the girl, Millicent?"
        # talk:34902103:"I will reward you in kind."
        assert t349006000_x31(text3=34902100, mode5=1)
        """State 2"""
        SetEventFlag(1050389210, FlagState.On)
        """State 7"""
        # lot:103100:Unalloyed Gold Needle
        assert t349006000_x3(lot1=103100)
        """State 8"""
        # talk:34902114:"Millicent rests at the church atop the cliff, beyond Sellia, the town yonder."
        # talk:34902115:"Tended to by the witless pests who worship her, or rather, her rotting sickness, as a god."
        # talk:34902116:"A wretched fate, indeed. The poor girl, she never wished for any of this."
        assert t349006000_x31(text3=34902114, mode5=1)
    elif not GetEventFlag(1050389211):
        """State 5"""
        # talk:34902200:"Do you find it peculiar?"
        # talk:34902201:"That I would show such concern for the girl."
        # talk:34902202:"Well, I'm the one that found her."
        # talk:34902203:"A mere babe, in the swamp of Aeonia."
        # talk:34902204:"She is one of my dear daughters."
        # talk:34902205:"But the rotting sickness erodes one's memory."
        # talk:34902206:"I doubt that she remembers the first thing about me."
        # talk:34902207:"Oh, I must be getting old. I didn't always worry so much."
        # talk:34902208:"Ha ha ha..."
        assert t349006000_x31(text3=34902200, mode5=1)
        """State 3"""
        SetEventFlag(1050389211, FlagState.On)
    else:
        """State 6"""
        # talk:34902700:"Now, all you need do is deliver the needle to Millicent."
        # talk:34902701:"She's convalescing in the church atop the cliff just beyond Sellia."
        # talk:34902702:"Do so, and you shall receive handsome recompense, of course."
        assert t349006000_x31(text3=34902700, mode5=1)
    """State 9"""
    return 0

def t349006000_x47():
    """State 0,1"""
    if not GetEventFlag(1050389215):
        """State 5"""
        # talk:34903000:"Thank you kindly."
        # talk:34903001:"For giving the needle to Millicent."
        # talk:34903002:"Now she, too, can begin her journey."
        # talk:34903003:"And stare her fate straight in the eye."
        # talk:34903004:"You've been a saint, through and through."
        # talk:34903005:"As thanks, I vow to impart to you my knowledge"
        # talk:34903006:"of the lost sorceries of the Sellians, descendants of the Eternal."
        assert t349006000_x31(text3=34903000, mode5=1)
        """State 2"""
        SetEventFlag(1050389215, FlagState.On)
        """State 3"""
        Label('L0')
        SetEventFlag(1050382704, FlagState.On)
    elif not GetEventFlag(1050389216):
        """State 6"""
        # talk:34903100:"Please make certain that little Millicent goes unharmed."
        # talk:34903101:"Like her mother, she has the stuff to be a great warrior,"
        # talk:34903102:"but commands only one arm, and is yet preciously young."
        assert t349006000_x31(text3=34903100, mode5=1)
        """State 4"""
        SetEventFlag(1050389216, FlagState.On)
        Goto('L0')
    elif not GetEventFlag(1050382704):
        """State 8"""
        # talk:34903500:"Ah, welcome, welcome. How may I help?"
        assert t349006000_x31(text3=34903500, mode5=1)
        Goto('L0')
    else:
        """State 7"""
        # talk:34903600:"Do you...need me for something else?"
        assert t349006000_x31(text3=34903600, mode5=1)
    """State 9"""
    return 0

def t349006000_x48():
    """State 0,1"""
    call = t349006000_x43()
    if call.Get() == 0:
        """State 2"""
        assert t349006000_x47()
        """State 3"""
        assert t349006000_x49()
    elif call.Done():
        pass
    """State 4"""
    return 0

def t349006000_x49():
    """State 0"""
    while True:
        """State 1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 11"""
        assert t349006000_x51()
        """State 3"""
        if GetEventFlag(4167):
            """State 12"""
            assert t349006000_x50()
        elif GetEventFlag(4168):
            """State 13"""
            assert t349006000_x54()
        else:
            """State 4"""
            pass
        """State 2"""
        # action:23490000:"Study sorcery"
        AddTalkListData(1, 23490000, -1)
        # action:23490011:"Study incantations"
        AddTalkListDataIf(GetEventFlag(1038519257), 2, 23490011, -1)
        # action:23490001:"Millicent paid a visit"
        AddTalkListDataIf(GetEventFlag(1050389218), 50, 23490001, -1)
        # action:23490002:"I gave Millicent the prosthesis"
        AddTalkListDataIf(GetEventFlag(1050389220), 50, 23490002, -1)
        # action:23490003:"About Millicent"
        AddTalkListDataIf(GetEventFlag(1050389222), 50, 23490003, -1)
        # action:23490004:"About Malenia"
        AddTalkListDataIf(GetEventFlag(1050389224), 50, 23490004, -1)
        # action:23490005:"What Millicent said"
        AddTalkListDataIf(GetEventFlag(1050389226), 50, 23490005, -1)
        # action:23490006:"Why are you crying?"
        AddTalkListDataIf(GetEventFlag(1050389229), 50, 23490006, -1)
        # action:23490009:"Become a flower?"
        AddTalkListDataIf(GetEventFlag(1050389236), 50, 23490009, -1)
        # action:23490010:"Become a flower?"
        AddTalkListDataIf(GetEventFlag(1050389231), 50, 23490010, -1)
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 8"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6"""
            OpenRegularShop(100175, 100184)
            RecordPlayLog(5)
            """State 7"""
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 10"""
            OpenRegularShop(100185, 100199)
            RecordPlayLog(5)
            """State 9"""
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 50:
            """State 15"""
            assert t349006000_x57() and CheckSpecificPersonTalkHasEnded(0)
            continue
        else:
            """State 14"""
            assert t349006000_x58()
            """State 17"""
            return 0
        """State 16"""
        assert t349006000_x60() and CheckSpecificPersonTalkHasEnded(0)

def t349006000_x50():
    """State 0,1"""
    if GetEventFlag(1050389266) and not GetEventFlag(1050389219):
        """State 2"""
        SetEventFlag(1050389218, FlagState.On)
    elif GetEventFlag(1038519257) and not GetEventFlag(1050389221):
        """State 3"""
        SetEventFlag(1050389220, FlagState.On)
    elif GetEventFlag(1050389221) and not GetEventFlag(1050389223):
        """State 4"""
        SetEventFlag(1050389222, FlagState.On)
    elif GetEventFlag(1050389217) and not GetEventFlag(1050389225):
        """State 5"""
        SetEventFlag(1050389224, FlagState.On)
    elif GetEventFlag(15009206) and not GetEventFlag(1050389227):
        """State 6"""
        SetEventFlag(1050389226, FlagState.On)
    else:
        """State 7"""
        pass
    """State 8"""
    return 0

def t349006000_x51():
    """State 0,1"""
    SetEventFlag(1050389218, FlagState.Off)
    SetEventFlag(1050389220, FlagState.Off)
    SetEventFlag(1050389222, FlagState.Off)
    SetEventFlag(1050389224, FlagState.Off)
    SetEventFlag(1050389226, FlagState.Off)
    SetEventFlag(1050389229, FlagState.Off)
    SetEventFlag(1050389231, FlagState.Off)
    SetEventFlag(1050389236, FlagState.Off)
    """State 2"""
    return 0

def t349006000_x52():
    """State 0,1"""
    if not GetEventFlag(1050389230):
        """State 3"""
        Label('L0')
        assert t349006000_x53()
        """State 4"""
        assert t349006000_x49()
    else:
        """State 2"""
        call = t349006000_x43()
        if call.Get() == 0:
            Goto('L0')
        elif call.Done():
            pass
    """State 5"""
    return 0

def t349006000_x53():
    """State 0,1"""
    if not GetEventFlag(1050382704) and not GetEventFlag(1050389230):
        """State 4"""
        # talk:34907100:"Oh, mm, I didn't notice you there."
        # talk:34907101:"Welcome. How may I help you?"
        # talk:34907102:"My apologies though, you hardly needed to see me like that."
        assert t349006000_x31(text3=34907100, mode5=1)
    elif GetEventFlag(1050389230) and not GetEventFlag(1050382704):
        """State 5"""
        # talk:34907500:"Welcome, welcome. How may I help you?"
        # talk:34907501:"Oh how I have counted the days. Millicent shall soon meet her sisters."
        assert t349006000_x31(text3=34907500, mode5=1)
        """State 3"""
        SetEventFlag(1050389233, FlagState.On)
    else:
        """State 6"""
        # talk:34903600:"Do you...need me for something else?"
        assert t349006000_x31(text3=34903600, mode5=1)
    """State 2"""
    SetEventFlag(1050382704, FlagState.On)
    """State 7"""
    return 0

def t349006000_x54():
    """State 0,1"""
    if not GetEventFlag(1050389230):
        """State 2"""
        SetEventFlag(1050389229, FlagState.On)
    elif GetEventFlag(1050389230) and not GetEventFlag(1050389237):
        """State 5"""
        SetEventFlag(1050389236, FlagState.On)
    elif GetEventFlag(1050389237):
        """State 3"""
        SetEventFlag(1050389231, FlagState.On)
    else:
        """State 4"""
        pass
    """State 6"""
    return 0

def t349006000_x55():
    """State 0,1"""
    if GetEventFlag(1050389218):
        """State 3"""
        assert t349006000_x62()
    elif GetEventFlag(1050389220):
        """State 4"""
        assert t349006000_x63()
    elif GetEventFlag(1050389222):
        """State 5"""
        assert t349006000_x64()
    elif GetEventFlag(1050389224):
        """State 6"""
        assert t349006000_x65()
    elif GetEventFlag(1050389226):
        """State 7"""
        assert t349006000_x66()
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t349006000_x56():
    """State 0,1"""
    if GetEventFlag(1050389229):
        """State 3"""
        assert t349006000_x67()
    elif GetEventFlag(1050389236):
        """State 5"""
        assert t349006000_x71()
    elif GetEventFlag(1050389231):
        """State 4"""
        assert t349006000_x68()
    else:
        """State 2"""
        pass
    """State 6"""
    return 0

def t349006000_x57():
    """State 0,1"""
    if GetEventFlag(4167):
        """State 3"""
        assert t349006000_x55()
    elif GetEventFlag(4168):
        """State 4"""
        assert t349006000_x56()
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t349006000_x58():
    """State 0,1"""
    if GetEventFlag(4168):
        """State 3"""
        assert t349006000_x59()
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t349006000_x59():
    """State 0,1"""
    if not GetEventFlag(1050389233):
        pass
    else:
        """State 2"""
        # talk:34907600:"When the time is ripe..."
        # talk:34907601:"Do what you must to ensure Millicent dies."
        assert t349006000_x31(text3=34907600, mode5=1)
    """State 3"""
    return 0

def t349006000_x60():
    """State 0,1"""
    if GetEventFlag(4167):
        """State 3"""
        assert t349006000_x61()
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t349006000_x61():
    """State 0,1"""
    if GetEventFlag(1050389228) and not GetEventFlag(1050389217):
        """State 3"""
        # talk:34905000:"Do you have an interest in rot incantations?"
        # talk:34905001:"Then you might like to learn something of the history..."
        # talk:34905002:"of Malenia, goddess of scarlet rot."
        assert t349006000_x31(text3=34905000, mode5=1)
        """State 2"""
        SetEventFlag(1050389217, FlagState.On)
    else:
        pass
    """State 4"""
    return 0

def t349006000_x62():
    """State 0,2"""
    # talk:34903200:"Oh, you noticed, did you?"
    # talk:34903201:"Indeed, Millicent did visit this hovel of a home."
    # talk:34903202:"It seems the memories eaten away by the rotting sickness yet remain, but faintly."
    # talk:34903203:"However, she has no need of me, any more."
    # talk:34903204:"No, she must embark on her journey, and stare her fate in the eye. I mustn't impede."
    # talk:34903205:"As I've aged, I've found the best way to aid the young..."
    # talk:34903206:"Is to be forgotten."
    assert t349006000_x31(text3=34903200, mode5=1)
    """State 1"""
    SetEventFlag(1050389219, FlagState.On)
    """State 3"""
    return 0

def t349006000_x63():
    """State 0,2"""
    # talk:34904000:"So, you gave Millicent a golden arm replacement…"
    # talk:34904001:"This is a wonderful development."
    # talk:34904002:"Thank you for your kindness."
    # talk:34904003:"Now Millicent may fully realise her true warrior's potential."
    # talk:34904004:"Like her beautiful mother."
    assert t349006000_x31(text3=34904000, mode5=1)
    """State 1"""
    SetEventFlag(1050389221, FlagState.On)
    """State 3"""
    return 0

def t349006000_x64():
    """State 0,2"""
    # talk:34904100:"The girl, Millicent. She is a bud."
    # talk:34904101:"Green and undeveloped, waiting to flower into magnificence."
    # talk:34904102:"What a wondrous day that will be."
    # talk:34904103:"In truth, before her, I'd never seen a bud of such superior quality."
    # talk:34904104:"She might very well outshine her sisters."
    assert t349006000_x31(text3=34904100, mode5=1)
    """State 1"""
    SetEventFlag(1050389223, FlagState.On)
    """State 3"""
    return 0

def t349006000_x65():
    """State 0,5"""
    # talk:34905100:"Queen Marika and her King Consort Radagon were blessed with twin demigods, and Malenia was one of them."
    # talk:34905101:"She was born an Empyrean, carrying the scarlet rot."
    # talk:34905102:"An Empyrean...is no mere demigod."
    # talk:34905103:"In the age of the Elden Ring, and Queen Marika,"
    # talk:34905104:"the precious Empyrean was born. A new god to forge a new Order."
    # talk:34905105:"Since Malenia fought Radahn, and the great scarlet flower blossomed in Aeonia, I have dedicated myself to her."
    # talk:34905106:"And to the resplendence of the Order of Rot. The cycle of decay and rebirth."
    assert t349006000_x31(text3=34905100, mode5=1)
    """State 3"""
    if not GetEventFlag(60842):
        """State 2"""
        # gesture:101:Desperate Prayer
        AcquireGesture(101)
        SetEventFlag(60842, FlagState.On)
    else:
        """State 4"""
        pass
    """State 1"""
    SetEventFlag(1050389225, FlagState.On)
    """State 6"""
    return 0

def t349006000_x66():
    """State 0,2"""
    # talk:34906000:"Oh, Millicent. Finding herself, is she?"
    # talk:34906001:"The words of a true innocent, the dear girl."
    # talk:34906002:"Well, perhaps this is just as it should be."
    # talk:34906003:"Little Millicent, following in the steps of her mother, no matter what."
    # talk:34906004:"This is their fate, after all."
    assert t349006000_x31(text3=34906000, mode5=1)
    """State 1"""
    SetEventFlag(1050389227, FlagState.On)
    """State 3"""
    return 0

def t349006000_x67():
    """State 0,2"""
    # talk:34907200:"Oh, it's just…"
    # talk:34907201:"I realised that I'd soon be saying my goodbyes to Millicent, and…"
    # talk:34907202:"My eyes began to well..."
    # talk:34907203:"She is to meet them very soon. Her sisters."
    # talk:34907204:"And when she does, she'll be defeated, surely, and begin to flower."
    assert t349006000_x31(text3=34907200, mode5=1)
    """State 1"""
    SetEventFlag(1050389230, FlagState.On)
    """State 3"""
    return 0

def t349006000_x68():
    """State 0,1"""
    # talk:34907400:"You can't tell me you don't wish to see it."
    # talk:34907401:"The superior bud that is Millicent, becoming the finest of flowers?"
    # talk:34907402:"I beg of you, kill her. With your own two hands."
    assert t349006000_x31(text3=34907400, mode5=1)
    """State 2"""
    return 0

def t349006000_x69():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6000:"Talk"
        call = t349006000_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                             flag4=6000)
        if call.Done():
            break
        elif GetDistanceToPlayer() < 16 and not GetEventFlag(1050382704) and not GetEventFlag(1050389230):
            """State 3"""
            # talk:34907000:"<sobbing>"
            call = t349006000_x33(text1=34907000, mode3=1)
            if call.Done():
                """State 4"""
                # actionbutton:6000:"Talk"
                call = t349006000_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                                     flag4=6000)
                if call.Done():
                    break
                elif CheckSpecificPersonTalkHasEnded(0) and GetCurrentStateElapsedTime() > 25:
                    pass
            elif GetEventFlag(1050382704) or GetDistanceToPlayer() > 26:
                """State 1"""
                pass
    """State 5"""
    return 0

def t349006000_x70():
    """State 0,1"""
    if not GetEventFlag(1050389234):
        """State 2"""
        # talk:34907610:"<sigh>"
        # talk:34907611:"Millicent, my daughter."
        # talk:34907612:"Why would you take out the needle?"
        # talk:34907613:"You were so close. So very close. To becoming the fairest of all flowers."
        # talk:34907614:"Would you disown us too? As your Mother did?"
        # talk:34907615:"We children of the scarlet rot?"
        assert t349006000_x30(text4=34907610, flag10=1050389234, mode6=1)
    else:
        """State 3"""
        # talk:34907800:"Millicent..."
        # talk:34907801:"Malenia..."
        # talk:34907802:"Do you detest us, so utterly?"
        assert t349006000_x31(text3=34907800, mode5=1)
    """State 4"""
    return 0

def t349006000_x71():
    """State 0,2"""
    # talk:34907210:"Which is why..."
    # talk:34907211:"If you happen to be present for the girl's fight with her sisters,"
    # talk:34907212:"I ask that you side with the sisters and kill Millicent."
    # talk:34907213:"It must be done by your hand; no other."
    # talk:34907214:"Millicent trusts you, rather deeply in fact."
    # talk:34907215:"Sever that trust. Nurtured by betrayal, her bud will flower most vividly."
    # talk:34907216:"When Malenia ascends to godhood, Millicent too shall be reborn."
    # talk:34907217:"As a scarlet valkyrie."
    assert t349006000_x31(text3=34907210, mode5=1)
    """State 1"""
    SetEventFlag(1050389237, FlagState.On)
    """State 3"""
    return 0

def t349006000_x72():
    """State 0,1"""
    if not GetEventFlag(1050389235):
        """State 2"""
        # talk:34908010:"<sobbing>"
        # talk:34908011:"O Millicent, my daughter..."
        # talk:34908012:"Who would prune your sapling flesh?"
        # talk:34908013:"Such...such cruel and vulgar violence..."
        # talk:34908014:"<sobbing>"
        assert t349006000_x30(text4=34908010, flag10=1050389235, mode6=1)
    else:
        """State 3"""
        # talk:34910100:"Oh, Millicent..."
        # talk:34910101:"My most promising little bud..."
        # talk:34910102:"<sobbing>"
        assert t349006000_x31(text3=34910100, mode5=1)
    """State 4"""
    return 0

