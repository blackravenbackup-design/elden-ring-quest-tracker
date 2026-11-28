# -*- coding: utf-8 -*-
def t224006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t224006000_x6(flag2=3763, flag3=3761, flag4=3762, val1=12, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag5=6000, flag6=6001, flag7=6000, flag8=6000, flag9=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t224006000_1000():
    """State 0,2,3"""
    assert t224006000_x37()
    """State 1"""
    EndMachine(1000)
    Quit()

def t224006000_1101():
    """State 0,2,3"""
    assert t224006000_x38()
    """State 1"""
    EndMachine(1101)
    Quit()

def t224006000_1102():
    """State 0,2,3"""
    t224006000_x39()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t224006000_2000():
    """State 0,2,3"""
    assert t224006000_x40()
    """State 1"""
    EndMachine(2000)
    Quit()

def t224006000_x0(actionbutton1=_, flag6=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag5=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag6) or GetEventFlag(flag11) or GetEventFlag(flag12) or GetEventFlag(flag13) or
                GetEventFlag(flag14))
        """State 4"""
        assert not GetEventFlag(flag5)
        """State 2"""
        if (GetEventFlag(flag5) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag6) and not GetEventFlag(flag11) and not GetEventFlag(flag12)
            and not GetEventFlag(flag13) and not GetEventFlag(flag14))):
            pass
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t224006000_x1():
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

def t224006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t224006000_x3(action1=22241010):
    """State 0,1"""
    # action:22241010:"Cannot do this during multiplayer"
    OpenGenericDialog(DialogBoxType.CenterBottom1, action1, DialogResult.Left, DialogBoxStyle.OrnateNoOptions, 1)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    return 0

def t224006000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t224006000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t224006000_x1()
    else:
        """State 4,7"""
        call = t224006000_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t224006000_x1()
    """State 9"""
    return 0

def t224006000_x5():
    """State 0,1"""
    assert t224006000_x1()
    """State 2"""
    return 0

def t224006000_x6(flag2=3763, flag3=3761, flag4=3762, val1=12, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag5=6000, flag6=6001, flag7=6000, flag8=6000, flag9=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t224006000_x23(flag2=flag2, flag3=flag3, flag4=flag4, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8,
                              flag9=flag9, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t224006000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t224006000_x7(val1=12, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag5=6000, flag6=6001, flag7=6000,
                  flag8=6000, flag9=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t224006000_x10(actionbutton1=actionbutton1, flag5=flag5, flag6=flag6, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t224006000_x14(val1=val1, z1=z1)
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
        elif GetEventFlag(flag9):
            Goto('L0')
        elif GetEventFlag(flag7) and not GetEventFlag(flag8) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t224006000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t224006000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t224006000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t224006000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t224006000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t224006000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t224006000_x9(flag2=3763, val2=10, val3=12):
    """State 0,8"""
    assert t224006000_x36()
    """State 1"""
    if GetEventFlag(flag2):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t224006000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t224006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t224006000_x10(actionbutton1=6000, flag5=6000, flag6=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t224006000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t224006000_x0(actionbutton1=actionbutton1, flag6=flag6, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag5=flag5))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t224006000_x11(machine1=_, val6=_):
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

def t224006000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t224006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t224006000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t224006000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t224006000_x13():
    """State 0,1"""
    assert t224006000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t224006000_x14(val1=12, z1=1):
    """State 0,2"""
    assert t224006000_x24()
    """State 1"""
    call = t224006000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t224006000_x26()
    """State 4"""
    return 0

def t224006000_x15():
    """State 0,1"""
    assert t224006000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t224006000_x16(val5=12):
    """State 0,1"""
    call = t224006000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t224006000_x27()
    """State 3"""
    return 0

def t224006000_x17():
    """State 0,1"""
    assert t224006000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t224006000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t224006000_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t224006000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t224006000_x29()
    """Unused"""
    """State 6"""
    return 0

def t224006000_x19():
    """State 0,2"""
    call = t224006000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t224006000_x20():
    """State 0,1"""
    assert t224006000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t224006000_x21():
    """State 0,1"""
    assert t224006000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t224006000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t224006000_x23(flag2=3763, flag3=3761, flag4=3762, val1=12, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag5=6000, flag6=6001, flag7=6000, flag8=6000, flag9=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t224006000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag2):
            """State 3"""
            Label('L0')
            call = t224006000_x9(flag2=flag2, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag2):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag3) or GetEventFlag(flag4):
            """State 2"""
            call = t224006000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag2):
                Goto('L0')
            elif not GetEventFlag(flag3) and not GetEventFlag(flag4):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t224006000_x35() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t224006000_x24():
    """State 0,1"""
    assert t224006000_x25()
    """State 2"""
    return 0

def t224006000_x25():
    """State 0,1"""
    assert t224006000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t224006000_x26():
    """State 0,1"""
    call = t224006000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t224006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t224006000_x27():
    """State 0,1"""
    call = t224006000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t224006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t224006000_x28():
    """State 0,1"""
    call = t224006000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t224006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t224006000_x29():
    """State 0,1"""
    call = t224006000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t224006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t224006000_x30(text5=_, flag10=_, mode5=1):
    """State 0,5"""
    assert t224006000_x2() and CheckSpecificPersonTalkHasEnded(0)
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
    SetEventFlag(flag10, FlagState.On)
    """State 6"""
    return 0

def t224006000_x31(text4=_, mode4=1):
    """State 0,4"""
    assert t224006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t224006000_x32(text1=_, flag1=_, mode3=1):
    """State 0,5"""
    assert t224006000_x33() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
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

def t224006000_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t224006000_x34():
    """State 0,1"""
    assert t224006000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t224006000_x35():
    """State 0,1"""
    assert t224006000_x1()
    """State 2"""
    return 0

def t224006000_x36():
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

def t224006000_x37():
    """State 0,1"""
    if GetEventFlag(3765):
        """State 3"""
        def WhilePaused():
            RequestAnimation(20039, -1)
        assert t224006000_x41()
    elif GetEventFlag(3767) or GetEventFlag(3766):
        """State 4"""
        def WhilePaused():
            RequestAnimation(20039, -1)
        assert t224006000_x59()
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t224006000_x38():
    """State 0,1"""
    if GetEventFlag(3765):
        """State 2"""
        # talk:22480000:"Ngh!"
        # talk:22480100:"Enough of that, Tarnished."
        # talk:22480101:"There is no fight without a foe."
        assert t224006000_x78(text2=22480000, text3=22480100)
    else:
        """State 3"""
        # talk:22481000:"Agh."
        # talk:22481100:"Cease this treachery at once."
        # talk:22481101:"Lady Ranni will be devastated."
        assert t224006000_x78(text2=22481000, text3=22481100)
    """State 4"""
    return 0

def t224006000_x39():
    """State 0,1"""
    if GetEventFlag(3765):
        """State 2"""
        # talk:22480200:"If that's the cloth you're cut from,"
        # talk:22480201:"Don't ever show your face again."
        # talk:22480202:"Not to me. And not to my liege."
        t224006000_x81(text1=22480200, flag1=1034499202)
        def WhilePaused():
            RequestAnimation(20039, -1)
        Quit()
    else:
        """State 3"""
        # talk:22481200:"This is a true shame."
        # talk:22481201:"Don't ever show your face again."
        # talk:22481202:"Not to me. And not to my liege."
        t224006000_x81(text1=22481200, flag1=1034499204)
        def WhilePaused():
            RequestAnimation(20039, -1)
        Quit()
    """Unused"""
    """State 4"""
    return 0

def t224006000_x40():
    """State 0,3"""
    # actionbutton:6360:"Talk"
    call = t224006000_x0(actionbutton1=6360, flag6=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag5=6000)
    if call.Done():
        """State 4"""
        return 0
    elif GetEventFlag(3768):
        """State 1,2"""
        Quit()

def t224006000_x41():
    """State 0,1"""
    if GetEventFlag(1034499205):
        """State 2"""
        if GetEventFlag(1034499206):
            """State 5"""
            assert t224006000_x45()
        else:
            """State 4"""
            assert t224006000_x44()
    else:
        """State 3"""
        assert t224006000_x43()
    """State 6"""
    return 0

def t224006000_x42():
    """State 0,2"""
    CombineMenuFlagAndEventFlag(6001, 232)
    CombineMenuFlagAndEventFlag(6001, 233)
    CombineMenuFlagAndEventFlag(6001, 234)
    CombineMenuFlagAndEventFlag(6001, 235)
    RecordPlayLog(9)
    """State 1"""
    OpenEnhanceShop(EnhanceType.UnlimitedRange)
    if not (CheckSpecificPersonMenuIsOpen(9, 0) and not CheckSpecificPersonGenericDialogIsOpen(0)):
        pass
    elif IsMultiplayerInProgress():
        """State 3"""
        assert t224006000_x1()
    """State 4"""
    return 0

def t224006000_x43():
    """State 0,1"""
    # talk:22400100:"Well, look at you. We don't receive many visitors."
    # talk:22400101:"I presume you are a Tarnished. What brings you here?"
    assert t224006000_x30(text5=22400100, flag10=1034499205, mode5=1)
    """State 2"""
    return 0

def t224006000_x44():
    """State 0,3"""
    # talk:22401000:"Oh, pardon me. It's hardly my place to ask, is it."
    # talk:22401001:"I am Iji. A blacksmith who once served the Carian royals…"
    # talk:22401002:"An old codger who refuses to retire his rusty hammer."
    # talk:22401003:"So, here I am, still quietly plying my trade, on this spot."
    # talk:22401004:"Perhaps you'd like a display? These bones are old, but still able."
    assert t224006000_x30(text5=22401000, flag10=1034499206, mode5=1)
    """State 1"""
    SetEventFlag(1034499208, FlagState.On)
    SetEventFlag(1034499209, FlagState.On)
    SetEventFlag(1034499230, FlagState.On)
    """State 2"""
    assert t224006000_x46()
    """State 4"""
    return 0

def t224006000_x45():
    """State 0,1"""
    if not GetEventFlag(1034492702):
        """State 2"""
        if not GetEventFlag(1034499207):
            """State 6"""
            # talk:22401100:"Well, it's kind of you to speak to me again."
            # talk:22401101:"Then I presume these old bones served their purpose, more or less?"
            assert t224006000_x30(text5=22401100, flag10=1034499207, mode5=1)
        else:
            """State 4"""
            # talk:22401200:"Brave Tarnished. Here to put my old bones to work again?"
            assert t224006000_x31(text4=22401200, mode4=1)
    else:
        """State 5"""
        # talk:22401500:"Something else for you?"
        assert t224006000_x31(text4=22401500, mode4=1)
    """State 3"""
    assert t224006000_x46()
    """State 7"""
    return 0

def t224006000_x46():
    """State 0,1"""
    SetEventFlag(1034492702, FlagState.On)
    while Loop('mainloop'):
        """State 2"""
        Label('L0')
        ClearPreviousMenuSelection()
        while True:
            """State 3"""
            ClearTalkListData()
            """State 9"""
            assert t224006000_x47()
            """State 4"""
            ShowShopMessage(TalkOptionsType.Regular)
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 5"""
            if GetTalkListEntryResult() == 1:
                """State 6,10"""
                assert t224006000_x48()
            elif GetTalkListEntryResult() == 2:
                Break('mainloop')
            elif GetTalkListEntryResult() == 3:
                """State 11"""
                assert t224006000_x49()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 4:
                """State 13"""
                assert t224006000_x51()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 5:
                """State 14"""
                assert t224006000_x52()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 20:
                """State 7,8"""
                OpenRegularShop(100225, 100249)
                assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            else:
                """State 15"""
                return 0
    """State 12"""
    assert t224006000_x50()
    Goto('L0')

def t224006000_x47():
    """State 0,1"""
    # action:22240020:"Purchase"
    AddTalkListData(20, 22240020, -1)
    # action:22240000:"Strengthen armaments"
    AddTalkListData(1, 22240000, -1)
    """State 3"""
    assert t224006000_x53()
    """State 2"""
    # action:20000009:"Leave"
    AddTalkListData(99, 20000009, -1)
    """State 4"""
    return 0

def t224006000_x48():
    """State 0,1"""
    if IsMultiplayerInProgress():
        """State 3"""
        # action:22241010:"Cannot do this during multiplayer"
        assert t224006000_x3(action1=22241010)
    else:
        """State 2"""
        def WhilePaused():
            RequestAnimation(20042, -1)
        assert t224006000_x42()
    """State 4"""
    return 0

def t224006000_x49():
    """State 0,1"""
    # talk:22401400:"Oh, watch out, there."
    # talk:22401401:"When I'm absorbed in my smithing, I lose sight of all else."
    # talk:22401402:"If you come too close, I'm apt to cause you harm."
    # talk:22401403:"I am, after all, terribly large compared to you, Tarnished."
    # talk:22401404:"You don't know how hard it is not to break anything while I work."
    assert t224006000_x30(text5=22401400, flag10=1034499211, mode5=1)
    """State 2"""
    return 0

def t224006000_x50():
    """State 0,1"""
    # talk:22401300:"Brave Tarnished. A word of warning, if you please."
    # talk:22401301:"This territory once belonged to the Carian royal family. Their manor lies not far beyond this point."
    # talk:22401302:"When the Raya Lucaria Academy turned on the Carians, the Knights of the Cuckoo descended on this tract."
    # talk:22401303:"After leveling it, they carried on to the manor."
    # talk:22401304:"The Carians were taken off guard, but their strength had not waned, and they repelled the knights' onslaught..."
    # talk:22401305:"By conjuring an enchanted snare that remains potent to this day."
    # talk:22401306:"That is why I say, Tarnished. Don't go near the manor."
    # talk:22401307:"Unless you wish to lie with the corpses of the heedless Knights of the Cuckoo."
    assert t224006000_x30(text5=22401300, flag10=1034499210, mode5=1)
    """State 2"""
    return 0

def t224006000_x51():
    """State 0,1"""
    # talk:22401600:"I've explained the peril."
    # talk:22401601:"Of the enchanted snare that remains at the royal Carian Manor."
    # talk:22401602:"Whatever you do, brave Tarnished, stay away from that deathtrap."
    assert t224006000_x31(text4=22401600, mode4=1)
    """State 2"""
    return 0

def t224006000_x52():
    """State 0,2"""
    # talk:22401700:"Blaidd actually did that, did he?"
    # talk:22401701:"Quite a rare occurrence, for such a guarded soul as he."
    # talk:22401702:"Perhaps he sensed something unusual about you."
    # talk:22401703:"At any rate, if you're friendly with Blaidd,"
    # talk:22401704:"I've something else that might suit you."
    assert t224006000_x30(text5=22401700, flag10=1034499212, mode5=1)
    """State 1"""
    SetEventFlag(1034509360, FlagState.On)
    """State 3"""
    return 0

def t224006000_x53():
    """State 0,1"""
    assert t224006000_x54()
    """State 2"""
    assert t224006000_x55()
    """State 3"""
    assert t224006000_x56()
    """State 4"""
    return 0

def t224006000_x54():
    """State 0,2"""
    SetEventFlag(1034499213, FlagState.Off)
    SetEventFlag(1034499214, FlagState.Off)
    SetEventFlag(1034499215, FlagState.Off)
    SetEventFlag(1034499216, FlagState.Off)
    """State 1"""
    SetEventFlagIf(not GetEventFlag(1034499211), 1034499214, FlagState.On)
    """State 3"""
    SetEventFlagIf(not GetEventFlag(1034499210), 1034499213, FlagState.On)
    SetEventFlagIf(GetEventFlag(1034499210), 1034499216, FlagState.On)
    """State 4"""
    SetEventFlagIf(not GetEventFlag(1034499212) and GetEventFlag(1044349256), 1034499215, FlagState.On)
    """State 5"""
    return 0

def t224006000_x55():
    """State 0,1"""
    if GetEventFlag(1034499214):
        """State 2"""
        SetEventFlag(1034499213, FlagState.Off)
        SetEventFlag(1034499215, FlagState.Off)
    else:
        """State 5"""
        if GetEventFlag(1034499213):
            """State 3"""
            SetEventFlag(1034499214, FlagState.Off)
            SetEventFlag(1034499215, FlagState.Off)
        else:
            """State 6"""
            if GetEventFlag(1034499215):
                """State 4"""
                SetEventFlag(1034499213, FlagState.Off)
                SetEventFlag(1034499214, FlagState.Off)
            else:
                pass
    """State 7"""
    return 0

def t224006000_x56():
    """State 0,1"""
    # action:22240001:"Talk"
    AddTalkListDataIf(GetEventFlag(1034499213), 2, 22240001, -1)
    # action:22240002:"Please take care"
    AddTalkListDataIf(GetEventFlag(1034499214), 3, 22240002, -1)
    # action:22240014:"Blaidd sent me"
    AddTalkListDataIf(GetEventFlag(1034499215), 5, 22240014, -1)
    # action:22240013:"About advice"
    AddTalkListDataIf(GetEventFlag(1034499216), 4, 22240013, -1)
    """State 2"""
    return 0

def t224006000_x57():
    """State 0,1"""
    if not GetEventFlag(1034492702):
        """State 2"""
        ShuffleRNGSeedIf(not CompareRNGValue(CompareType.Equal, 0) != -1, 2)
        if CompareRNGValue(CompareType.Equal, 0) == True:
            """State 3"""
            # talk:22403600:"Well, my fellow. How may I serve you?"
            # talk:22403601:"As war counsellor, or as blacksmith?"
            assert t224006000_x31(text4=22403600, mode4=1)
        else:
            """State 4"""
            # talk:22403700:"Greetings, my fellow. How can I help?"
            assert t224006000_x31(text4=22403700, mode4=1)
    else:
        """State 5"""
        # talk:22403800:"Something else for you?"
        assert t224006000_x31(text4=22403800, mode4=1)
    """State 6"""
    return 0

def t224006000_x58():
    """State 0,1"""
    SetEventFlag(1034492702, FlagState.On)
    while Loop('mainloop'):
        """State 2"""
        ClearPreviousMenuSelection()
        while True:
            """State 3"""
            Label('L0')
            ClearTalkListData()
            """State 10"""
            assert t224006000_x60()
            """State 4"""
            ShowShopMessage(TalkOptionsType.Regular)
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 5"""
            if GetTalkListEntryResult() == 1:
                Break('mainloop')
            elif GetTalkListEntryResult() == 2:
                """State 11"""
                assert t224006000_x62()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 3:
                """State 15"""
                assert t224006000_x79()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 4:
                """State 16"""
                assert t224006000_x69()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 5:
                """State 17"""
                assert t224006000_x70()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 6:
                """State 21"""
                assert t224006000_x71()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 7:
                """State 20"""
                assert t224006000_x80()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 8:
                """State 18"""
                assert t224006000_x76()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 9:
                """State 19"""
                assert t224006000_x77()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 10:
                """State 12"""
                assert t224006000_x61()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 11:
                """State 13"""
                assert t224006000_x63()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 12:
                """State 14"""
                assert t224006000_x64()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 13:
                """State 22"""
                assert t224006000_x72()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 14:
                """State 23"""
                assert t224006000_x73()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 15:
                """State 24"""
                assert t224006000_x83()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 16:
                """State 25"""
                assert t224006000_x84()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 20:
                """State 7,8"""
                OpenRegularShop(100225, 100249)
                assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            else:
                """State 26"""
                return 0
    """State 6,9"""
    assert t224006000_x48()
    Goto('L0')

def t224006000_x59():
    """State 0,1"""
    if GetEventFlag(1034509433):
        """State 2"""
        if not GetEventFlag(1034499233):
            """State 6"""
            # talk:22415000:"Oh, there you are. Good of you to drop by."
            # talk:22415001:"Have you heard? Lady Ranni has departed on her journey."
            # talk:22415002:"Along the dark path of the Empyrean, from Renna's Rise, as she calls it."
            # talk:22415003:"It would not have been possible without you."
            # talk:22415004:"As Lady Ranni's war counsellor, and moreover, her childhood warden, I express my deepest gratitude."
            # talk:22415005:"You, and only you, were Lady Ranni's true champion."
            assert t224006000_x30(text5=22415000, flag10=1034499233, mode5=1)
        else:
            """State 4"""
            Label('L0')
            assert t224006000_x57()
    elif GetEventFlag(9130):
        """State 3"""
        if not GetEventFlag(1034499238) and GetEventFlag(1034509412):
            """State 7"""
            # talk:22404000:"Ah, you've finally come. Blaidd told me everything."
            # talk:22404001:"You've defeated General Radahn, unlocking the stars."
            # talk:22404002:"The General was blighted by scarlet rot and driven to madness,\nbut not long ago he was hailed as the mightiest demigod of them all."
            # talk:22404003:"There is no parallel to your achievement. Nor to Lady Ranni's acute judgement of character."
            # talk:22404004:"Thanks to you, Lady Ranni's fate once again stirs, and the path to Nokron has opened."
            # talk:22404005:"Descend underground where the fallen star struck Limgrave."
            # talk:22404006:"And make it yours. The precious treasure of Nokron."
            assert t224006000_x30(text5=22404000, flag10=1034499238, mode5=1)
        else:
            Goto('L0')
    else:
        Goto('L0')
    """State 5"""
    assert t224006000_x58()
    """State 8"""
    return 0

def t224006000_x60():
    """State 0,1"""
    # action:22240020:"Purchase"
    AddTalkListData(20, 22240020, -1)
    # action:22240000:"Strengthen armaments"
    AddTalkListData(1, 22240000, -1)
    """State 3"""
    assert t224006000_x65()
    """State 2"""
    # action:20000009:"Leave"
    AddTalkListData(99, 20000009, -1)
    """State 4"""
    return 0

def t224006000_x61():
    """State 0,1"""
    # talk:22403100:"Blaidd is Lady Ranni's stepbrother."
    # talk:22403101:"Ranni's mother, Queen Rennala, approved of him, and they played like siblings from childhood."
    # talk:22403102:"They were always happy to have me tag along, as well."
    # talk:22403103:"When Lady Ranni renounced her flesh, and chose the dark path of the Empyrean,"
    # talk:22403104:"Blaidd and I swore allegiance as vassals,"
    # talk:22403105:"but none of us will ever forget our earliest days together."
    # talk:22403106:"Promise to look after Blaidd for me, will you?"
    # talk:22403107:"The man is honest to a fault. But fortunately, now he has you."
    assert t224006000_x30(text5=22403100, flag10=1034499223, mode5=1)
    """State 2"""
    return 0

def t224006000_x62():
    """State 0,1"""
    # talk:22403000:"I take it you've heard of the Eternal City of Nokstella?"
    # talk:22403001:"Well, it has a twin, known as Nokron. The other Eternal City."
    # talk:22403002:"After years of expeditions, we've determined the location of Nokron."
    # talk:22403003:"By going underground through the well in the Mistwood of Limgrave, you can see Nokron up above."
    # talk:22403004:"Only, we've failed to find a path leading to the city."
    # talk:22403005:"Blaidd's made a good go of it, but I'm afraid this has him quite stumped."
    # talk:22403006:"To be honest, I'm not sure where to go from here..."
    assert t224006000_x30(text5=22403000, flag10=1034499222, mode5=1)
    """State 2"""
    return 0

def t224006000_x63():
    """State 0,2,3"""
    # talk:22403200:"Jerren. Now, that's a name I haven't heard for a while."
    # talk:22403201:"Before taking up the banner of General Radahn, he was a guest of the Carian royal family."
    # talk:22403202:"An expert swordsman, to be sure, but ever the eccentric."
    # talk:22403203:"No surprise he'd get wrapped up in some festival."
    # talk:22403204:"Oh, no, wait..."
    # talk:22403205:"How did I not see it before!"
    # talk:22403206:"I ought to retire as war counsellor for such a gross oversight!"
    # talk:22403207:"Let me explain. The fate of the Carian royal family is guided by the stars."
    # talk:22403208:"As is the fate of Lady Ranni, first heir in the Carian royal line."
    # talk:22403209:"But General Radahn is the conqueror of the stars."
    # talk:22403210:"Who stood up to the swirling constellations, halting their movement in a smashing victory."
    # talk:22403211:"And so, if General Radahn were defeated, the stars would once again resume their movement."
    # talk:22403212:"As would Lady Ranni's destiny."
    # talk:22403213:"Perhaps, even, revealing the elusive path. That leads to Nokron."
    assert t224006000_x30(text5=22403200, flag10=1034499220, mode5=1)
    """State 1"""
    Label('L0')
    SetEventFlag(1034499224, FlagState.On)
    """State 5"""
    return 0
    """Unused"""
    """State 4"""
    # talk:22403250:"Jerren. Now, that's a name I haven't heard for a while."
    # talk:22403251:"Before taking up the banner of General Radahn, he was a guest of the Carian royal family."
    # talk:22403252:"An expert swordsman, to be sure, but ever the eccentric."
    # talk:22403253:"No surprise he'd get wrapped up in some festival."
    assert t224006000_x30(text5=22403250, flag10=1034499220, mode5=1)
    Goto('L0')

def t224006000_x64():
    """State 0,1"""
    # talk:22403900:"Go with Blaidd to the festival grounds."
    # talk:22403901:"Should General Radahn be defeated, the stars would once again resume their movement."
    # talk:22403902:"Perhaps revealing the elusive path to Nokron."
    assert t224006000_x31(text4=22403900, mode4=1)
    """State 2"""
    return 0

def t224006000_x65():
    """State 0,1"""
    assert t224006000_x66()
    """State 2"""
    assert t224006000_x67()
    """State 3"""
    assert t224006000_x68()
    """State 4"""
    return 0

def t224006000_x66():
    """State 0,1"""
    SetEventFlag(1034499225, FlagState.Off)
    SetEventFlag(1034499226, FlagState.Off)
    SetEventFlag(1034499227, FlagState.Off)
    SetEventFlag(1034499228, FlagState.Off)
    SetEventFlag(1034499229, FlagState.Off)
    SetEventFlag(1034499244, FlagState.Off)
    SetEventFlag(1034499245, FlagState.Off)
    SetEventFlag(1034499246, FlagState.Off)
    SetEventFlag(1034499221, FlagState.Off)
    SetEventFlag(1034499249, FlagState.Off)
    SetEventFlag(1034499247, FlagState.Off)
    SetEventFlag(1034499248, FlagState.Off)
    SetEventFlag(1034499231, FlagState.Off)
    SetEventFlag(1034499234, FlagState.Off)
    SetEventFlag(1034499235, FlagState.Off)
    """State 3"""
    if GetEventFlag(1034509433):
        """State 7"""
        assert t224006000_x74()
        """State 6"""
        assert t224006000_x82()
    else:
        """State 5"""
        assert t224006000_x74()
        """State 2"""
        SetEventFlagIf(not GetEventFlag(1034499223) and not GetEventFlag(9130), 1034499227, FlagState.On)
        """State 4"""
        assert t224006000_x75()
    """State 8"""
    return 0

def t224006000_x67():
    """State 0,1"""
    return 0

def t224006000_x68():
    """State 0,1"""
    # action:22240003:"About Nokron"
    AddTalkListDataIf(GetEventFlag(1034499225), 2, 22240003, -1)
    # action:22240008:"Talk"
    AddTalkListDataIf(GetEventFlag(1034499244), 4, 22240008, -1)
    # action:22240015:"Talk"
    AddTalkListDataIf(GetEventFlag(1034499246), 6, 22240015, -1)
    # action:22240011:"Why is Blaidd in the Evergaol?"
    AddTalkListDataIf(GetEventFlag(1034499247), 8, 22240011, -1)
    # action:22240012:"Blaidd's death"
    AddTalkListDataIf(GetEventFlag(1034499248), 9, 22240012, -1)
    # action:22240005:"About Blaidd"
    AddTalkListDataIf(GetEventFlag(1034499227), 10, 22240005, -1)
    # action:22240006:"About Jerren"
    AddTalkListDataIf(GetEventFlag(1034499228), 11, 22240006, -1)
    # action:22240016:"About Jerren"
    AddTalkListDataIf(GetEventFlag(1034499221), 13, 22240016, -1)
    # action:22240010:"About Jerren"
    AddTalkListDataIf(GetEventFlag(1034499249), 14, 22240010, -1)
    # action:22240017:"Talk"
    AddTalkListDataIf(GetEventFlag(1034499234), 15, 22240017, -1)
    # action:22240018:"Talk"
    AddTalkListDataIf(GetEventFlag(1034499235), 16, 22240018, -1)
    # action:22240009:"About Blaidd"
    AddTalkListDataIf(GetEventFlag(1034499245), 5, 22240009, -1)
    # action:22240003:"About Nokron"
    AddTalkListDataIf(GetEventFlag(1034499226), 3, 22240003, -1)
    # action:22240015:"Talk"
    AddTalkListDataIf(GetEventFlag(1034499231), 7, 22240015, -1)
    # action:22240007:"Please go to the festival grounds"
    AddTalkListDataIf(GetEventFlag(1034499229), 12, 22240007, -1)
    """State 2"""
    return 0

def t224006000_x69():
    """State 0,1"""
    # talk:22404100:"Oh, Blaidd wanted me to tell you."
    # talk:22404101:"Not to bother waiting for him, and head straight to Nokron."
    # talk:22404102:"Blaidd has been given an important task."
    # talk:22404103:"Apparently, a matter of great urgency."
    assert t224006000_x30(text5=22404100, flag10=1034499239, mode5=1)
    """State 2"""
    return 0

def t224006000_x70():
    """State 0,1"""
    # talk:22404200:"You need not await Blaidd."
    # talk:22404201:"Descend underground alone where the fallen star struck Limgrave."
    # talk:22404202:"And make it yours. The precious treasure of Nokron."
    # talk:22404203:"So that Lady Ranni may tread the dark path of the Empyrean."
    assert t224006000_x31(text4=22404200, mode4=1)
    """State 2"""
    return 0

def t224006000_x71():
    """State 0,1"""
    # talk:22410100:"Thanks to you, Lady Ranni's fate once again stirs, and the path to Nokron has opened."
    # talk:22410101:"Descend underground where the fallen star struck Limgrave."
    # talk:22410102:"And make it yours. The precious treasure of Nokron."
    # talk:22410103:"So that Lady Ranni may tread the dark path of the Empyrean."
    assert t224006000_x30(text5=22410100, flag10=1034499240, mode5=1)
    """State 2"""
    return 0

def t224006000_x72():
    """State 0,1"""
    # talk:22405100:"Jerren. Now, that's a name I haven't heard for a while."
    # talk:22405101:"Before taking up the banner of General Radahn, he was a guest of the Carian royal family."
    # talk:22405102:"An expert swordsman, to be sure, but ever the eccentric."
    # talk:22405103:"It's funny how things happen."
    # talk:22405104:"Jerren and I parted ways long, long ago, yet here he is, playing his part in Lady Ranni's fate."
    # talk:22405105:"I'm afraid I never saw it coming. And I thought myself a capable war counsellor..."
    assert t224006000_x30(text5=22405100, flag10=1034499220, mode5=1)
    """State 2"""
    return 0

def t224006000_x73():
    """State 0,1"""
    # talk:22405000:"Now the festival is over, and General Radahn is defeated..."
    # talk:22405001:"Jerren's duties are finally fulfilled."
    # talk:22405002:"Though we served different masters, I could see he was truly adept in his role."
    # talk:22405003:"Now the time has come to remind him of an old promise made."
    # talk:22405004:"With the stars of fate set into motion, a certain sorceress is dispossessed of her immortality..."
    # talk:22405005:"Finally, we can be rid of a longstanding Carian weed..."
    assert t224006000_x30(text5=22405000, flag10=1034499243, mode5=1)
    """State 2"""
    return 0

def t224006000_x74():
    """State 0,13"""
    if GetEventFlag(9130):
        """State 9"""
        if GetEventFlag(3617) and GetEventFlag(3603):
            pass
        else:
            """State 1"""
            if GetEventFlag(1044359255):
                """State 7"""
                if GetEventFlag(1034499241):
                    pass
                else:
                    """State 8"""
                    SetEventFlag(1034499247, FlagState.On)
            else:
                """State 14"""
                if GetEventFlag(1034509433):
                    pass
                else:
                    """State 2"""
                    if GetEventFlag(1034509412):
                        """State 3"""
                        if not GetEventFlag(1034499239):
                            """State 4"""
                            SetEventFlag(1034499244, FlagState.On)
                        else:
                            """State 5"""
                            SetEventFlag(1034499245, FlagState.On)
                    else:
                        """State 10"""
                        if GetEventFlag(1034499240):
                            """State 11"""
                            SetEventFlag(1034499231, FlagState.On)
                        else:
                            """State 6"""
                            SetEventFlag(1034499246, FlagState.On)
    else:
        """State 12"""
        SetEventFlagIf(not GetEventFlag(1034499222) and not GetEventFlag(1034499220), 1034499225, FlagState.On)
        SetEventFlagIf(GetEventFlag(1034499222) and not GetEventFlag(1034499220), 1034499226, FlagState.On)
    """State 15"""
    return 0

def t224006000_x75():
    """State 0,5"""
    if GetEventFlag(9130):
        """State 1"""
        if GetEventFlag(1051369210):
            """State 10"""
            if GetEventFlag(1034499220):
                """State 3"""
                if GetEventFlag(1034499243):
                    pass
                else:
                    """State 4"""
                    SetEventFlag(1034499249, FlagState.On)
            else:
                """State 2"""
                SetEventFlag(1034499221, FlagState.On)
        else:
            pass
    else:
        """State 9"""
        if GetEventFlag(1051369210):
            """State 6"""
            if GetEventFlag(1034499220):
                """State 8"""
                SetEventFlag(1034499229, FlagState.On)
            else:
                """State 7"""
                SetEventFlag(1034499228, FlagState.On)
        else:
            pass
    """State 11"""
    return 0

def t224006000_x76():
    """State 0,1"""
    # talk:22406000:"I presume you've spoken with Blaidd?"
    # talk:22406001:"Very well. There is something you should know."
    # talk:22406002:"The Two Fingers gave Blaidd to Lady Ranni, as a faithful follower. Her very shadow, incapable of treachery."
    # talk:22406003:"But if Lady Ranni, as an Empyrean, resists being an instrument of the Two Fingers,"
    # talk:22406004:"the shadow will go mad, transforming from a follower into a horrid curse."
    # talk:22406005:"But such is his destiny. In such matters, Blaidd's own thoughts hold no weight."
    # talk:22406006:"It pains me so, but he must be neutralised. For Lady Ranni's sake."
    assert t224006000_x30(text5=22406000, flag10=1034499241, mode5=1)
    """State 2"""
    return 0

def t224006000_x77():
    """State 0,1"""
    # talk:22407000:"Unthinkable, how could Blaidd..."
    # talk:22407001:"How did he break free from his cell?"
    # talk:22407002:"No, more importantly..."
    # talk:22407003:"Blaidd became a curse that plagued Lady Ranni, yet even in madness, gave himself to her."
    # talk:22407004:"I've made a grave misjudgment. And I thought myself a capable war counsellor..."
    # talk:22407005:"I'll catch up with you soon enough, Blaidd."
    # talk:22407006:"When I do, I only hope you'll accept my apology."
    assert t224006000_x30(text5=22407000, flag10=1034499242, mode5=1)
    """State 2"""
    return 0

def t224006000_x78(text2=_, text3=_):
    """State 0,1"""
    if not GetEventFlag(1034492700):
        """State 3"""
        assert t224006000_x32(text1=text2, flag1=1034492700, mode3=1)
    elif not GetEventFlag(1034492701):
        """State 4"""
        assert t224006000_x32(text1=text3, flag1=1034492701, mode3=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t224006000_x79():
    """State 0,1"""
    # talk:22403000:"I take it you've heard of the Eternal City of Nokstella?"
    # talk:22403001:"Well, it has a twin, known as Nokron. The other Eternal City."
    # talk:22403002:"After years of expeditions, we've determined the location of Nokron."
    # talk:22403003:"By going underground through the well in the Mistwood of Limgrave, you can see Nokron up above."
    # talk:22403004:"Only, we've failed to find a path leading to the city."
    # talk:22403005:"Blaidd's made a good go of it, but I'm afraid this has him quite stumped."
    # talk:22403006:"To be honest, I'm not sure where to go from here..."
    assert t224006000_x31(text4=22403000, mode4=1)
    """State 2"""
    return 0

def t224006000_x80():
    """State 0,1"""
    # talk:22410100:"Thanks to you, Lady Ranni's fate once again stirs, and the path to Nokron has opened."
    # talk:22410101:"Descend underground where the fallen star struck Limgrave."
    # talk:22410102:"And make it yours. The precious treasure of Nokron."
    # talk:22410103:"So that Lady Ranni may tread the dark path of the Empyrean."
    assert t224006000_x31(text4=22410100, mode4=1)
    """State 2"""
    return 0

def t224006000_x81(text1=_, flag1=_):
    """State 0,1"""
    if not GetEventFlag(flag1) and not GetEventFlag(1034492704):
        """State 4"""
        SetEventFlag(1034492703, FlagState.On)
        def ExitPause():
            SetEventFlag(1034492703, FlagState.Off)
        assert t224006000_x32(text1=text1, flag1=flag1, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
        """State 3"""
        Quit()
    else:
        """State 2"""
        Quit()
    """Unused"""
    """State 5"""
    return 0

def t224006000_x82():
    """State 0,4"""
    if GetEventFlag(3617) and GetEventFlag(3603):
        """State 1"""
        if GetEventFlag(1034499242):
            pass
        else:
            """State 2"""
            SetEventFlag(1034499248, FlagState.On)
    else:
        """State 3"""
        SetEventFlagIf(not GetEventFlag(1034499232), 1034499234, FlagState.On)
        SetEventFlagIf(GetEventFlag(1034499232), 1034499235, FlagState.On)
    """State 5"""
    return 0

def t224006000_x83():
    """State 0,1"""
    # talk:22415100:"My purpose is nearing its end."
    # talk:22415101:"I've served Lady Ranni for as long as I can remember..."
    # talk:22415102:"It has been a long and wondrous journey."
    # talk:22415103:"Now Lady Ranni is in your hands."
    # talk:22415104:"I pray that you serve her well, unto the very end."
    assert t224006000_x30(text5=22415100, flag10=1034499232, mode5=1)
    """State 2"""
    return 0

def t224006000_x84():
    """State 0,1"""
    # talk:22415300:"Lady Ranni has departed on her journey."
    # talk:22415301:"Along the dark path of the Empyrean, from Renna's Rise, as she calls it."
    # talk:22415302:"Now Lady Ranni is in your hands."
    # talk:22415303:"I pray that you serve her well, unto the very end."
    assert t224006000_x31(text4=22415300, mode4=1)
    """State 2"""
    return 0

