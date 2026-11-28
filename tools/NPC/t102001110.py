# -*- coding: utf-8 -*-
def t102001110_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t102001110_x6(flag1=3483, flag2=3481, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t102001110_1000():
    """State 0,2,3"""
    assert t102001110_x34()
    """State 1"""
    EndMachine(1000)
    Quit()

def t102001110_2000():
    """State 0,2,3"""
    assert t102001110_x35()
    """State 1"""
    EndMachine(2000)
    Quit()

def t102001110_x0(actionbutton1=_, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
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

def t102001110_x1():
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

def t102001110_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t102001110_x3(lot1=101100):
    """State 0,1"""
    # lot:101100:Talisman Pouch
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t102001110_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t102001110_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t102001110_x1()
    else:
        """State 4,7"""
        call = t102001110_x31()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t102001110_x1()
    """State 9"""
    return 0

def t102001110_x5():
    """State 0,1"""
    assert t102001110_x1()
    """State 2"""
    return 0

def t102001110_x6(flag1=3483, flag2=3481, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t102001110_x23(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t102001110_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t102001110_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t102001110_x10(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t102001110_x14(val1=val1, z1=z1)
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
            call = t102001110_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t102001110_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t102001110_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t102001110_x8(val2=10, val3=12):
    """State 0,1"""
    call = t102001110_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t102001110_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t102001110_x9(flag1=3483, val2=10, val3=12):
    """State 0,8"""
    assert t102001110_x33()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t102001110_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t102001110_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t102001110_x10(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t102001110_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t102001110_x0(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t102001110_x11(machine1=_, val6=_):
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

def t102001110_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t102001110_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t102001110_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t102001110_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t102001110_x13():
    """State 0,1"""
    assert t102001110_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t102001110_x14(val1=5, z1=1):
    """State 0,2"""
    assert t102001110_x24()
    """State 1"""
    call = t102001110_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t102001110_x26()
    """State 4"""
    return 0

def t102001110_x15():
    """State 0,1"""
    assert t102001110_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t102001110_x16(val5=12):
    """State 0,1"""
    call = t102001110_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t102001110_x27()
    """State 3"""
    return 0

def t102001110_x17():
    """State 0,1"""
    assert t102001110_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t102001110_x18(val2=10, val3=12):
    """State 0,5"""
    assert t102001110_x33()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t102001110_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t102001110_x29()
    """Unused"""
    """State 6"""
    return 0

def t102001110_x19():
    """State 0,2"""
    call = t102001110_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t102001110_x20():
    """State 0,1"""
    assert t102001110_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t102001110_x21():
    """State 0,1"""
    assert t102001110_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t102001110_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t102001110_x23(flag1=3483, flag2=3481, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t102001110_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t102001110_x9(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t102001110_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t102001110_x32() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t102001110_x24():
    """State 0,1"""
    assert t102001110_x25()
    """State 2"""
    return 0

def t102001110_x25():
    """State 0,1"""
    assert t102001110_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t102001110_x26():
    """State 0,1"""
    call = t102001110_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t102001110_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t102001110_x27():
    """State 0,1"""
    call = t102001110_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t102001110_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t102001110_x28():
    """State 0,1"""
    call = t102001110_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t102001110_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t102001110_x29():
    """State 0,1"""
    call = t102001110_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t102001110_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t102001110_x30(text1=_, mode3=1):
    """State 0,4"""
    assert t102001110_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t102001110_x31():
    """State 0,1"""
    assert t102001110_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t102001110_x32():
    """State 0,1"""
    assert t102001110_x1()
    """State 2"""
    return 0

def t102001110_x33():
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

def t102001110_x34():
    """State 0,1"""
    if GetEventFlag(3485):
        """State 3"""
        def WhilePaused():
            GiveSpEffectToEntityIf(DoesSelfHaveSpEffect(9600), 11100720, 9600)
        assert t102001110_x36()
    elif GetEventFlag(3486):
        """State 4"""
        def WhilePaused():
            GiveSpEffectToEntityIf(DoesSelfHaveSpEffect(9600), 11100720, 9600)
        assert t102001110_x37()
    elif GetEventFlag(3487):
        """State 5"""
        assert t102001110_x38()
    elif GetEventFlag(3488):
        """State 6"""
        assert t102001110_x39()
    elif GetEventFlag(3489):
        """State 7"""
        assert t102001110_x48()
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t102001110_x35():
    """State 0,1"""
    if GetEventFlag(3489):
        """State 2,4"""
        Label('L0')
        # actionbutton:6320:"Examine"
        call = t102001110_x0(actionbutton1=6320, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                             flag4=6000)
        if call.Done():
            pass
        elif not GetEventFlag(3489):
            """State 5"""
            Label('L1')
            # actionbutton:6000:"Talk"
            call = t102001110_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                                 flag4=6000)
            if call.Done():
                pass
            elif GetEventFlag(3489):
                Goto('L0')
    else:
        """State 3"""
        Goto('L1')
    """State 6"""
    return 0

def t102001110_x36():
    """State 0,1"""
    if not GetEventFlag(11109356):
        """State 2,5"""
        # talk:10200100:"Are you that new Tarnished?"
        # talk:10200101:"You've done well. I am Enia, the Finger Reader."
        # talk:10200102:"I interpret the words of the Fingers, envoys to the Greater Will."
        # talk:10200103:"Look there. The Fingers tremble. To welcome you, shardbearer."
        # talk:10200104:"Let their wisdom wash over you."
        # talk:10200105:""Great Elden Ring, root of the Golden Order.""
        # talk:10200106:""Anchor of all lands, giver of grace, wellspring of all joy.""
        # talk:10200107:""Until it was shattered.""
        # talk:10200108:""The tragic corruption of the Order has taken its toll.""
        # talk:10200109:""Across the realm, life lies in ruin. Fallen to pieces.""
        # talk:10200110:""Foul curses and misery spread, unabating.""
        # talk:10200111:""But the Greater Will has not abandoned the realm, nor the life that inhabits it.""
        # talk:10200112:""So it is that the Tarnished are guided by grace. Called to act.""
        # talk:10200113:""Brave Tarnished, your Great Rune is a handsome shard of the Elden Ring.""
        # talk:10200114:""Seek another of its kind.""
        # talk:10200115:""To become Elden Lord, and restore the Golden Order.""
        # talk:10200116:"Let the words of the Fingers guide you."
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t102001110_x30(text1=10200100, mode3=1)
        """State 3"""
        SetEventFlag(11109356, FlagState.On)
        SetEventFlag(11109358, FlagState.On)
    else:
        """State 4,6"""
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t102001110_x46()
    """State 7"""
    return 0

def t102001110_x37():
    """State 0,1"""
    if not GetEventFlag(11109370):
        """State 3,4"""
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t102001110_x40()
    else:
        """State 2,5"""
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t102001110_x43()
    """State 6"""
    return 0

def t102001110_x38():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(20000, -1)
    assert t102001110_x47()
    """State 2"""
    return 0

def t102001110_x39():
    """State 0,1"""
    if not GetEventFlag(11109395):
        """State 2,5"""
        # talk:10204000:"You've done it, I see."
        # talk:10204001:"What use do you have for me, now?"
        # talk:10204002:"I am a Finger Reader. I will remain here, until their dialogue ends, and the Fingers speak again."
        # talk:10204003:"Do as you please. Take whatever course seems most worthy to you."
        # talk:10204004:"Now, you may go."
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t102001110_x30(text1=10204000, mode3=1)
        """State 3"""
        SetEventFlag(11109395, FlagState.On)
        SetEventFlag(11109358, FlagState.On)
    else:
        """State 4,6"""
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t102001110_x45()
    """State 7"""
    return 0

def t102001110_x40():
    """State 0,4"""
    # talk:10201000:"I had my doubts, but...my, look at you."
    # talk:10201001:"Only once before have I seen two Great Runes together."
    # talk:10201002:"Look there. The Fingers shudder with exuberance."
    # talk:10201003:""Fine work, brave Tarnished. The Greater Will is pleased.""
    # talk:10201004:""You have earned the right to become Elden Lord.""
    # talk:10201005:""Now, seek the Erdtree, and an audience with Queen Marika.""
    # talk:10201006:""To become Elden Lord, and restore the Golden Order.""
    # talk:10201007:"The Fingers expect..."
    # talk:10201008:"As much from you as they do young Gideon."
    # talk:10201009:"Take this. A token of farewell."
    assert t102001110_x30(text1=10201000, mode3=1)
    """State 1"""
    SetEventFlag(11109370, FlagState.On)
    SetEventFlag(11109358, FlagState.On)
    """State 2"""
    # lot:101100:Talisman Pouch
    assert t102001110_x3(lot1=101100)
    """State 3"""
    # talk:10201100:"Now, go forth."
    # talk:10201101:"Become Elden Lord."
    assert t102001110_x30(text1=10201100, mode3=1)
    """State 5"""
    return 0

def t102001110_x41():
    """State 0,1"""
    ClearPreviousMenuSelection()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 14"""
        assert t102001110_x50()
        """State 9"""
        # action:21020001:"About Great Runes"
        AddTalkListData(3, 21020001, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 3"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 5,12"""
            assert t102001110_x42()
        elif GetTalkListEntryResult() == 2:
            """State 8,13"""
            assert t102001110_x49()
        elif GetTalkListEntryResult() == 3:
            """State 6,10"""
            # talk:10200200:"Ahh, Great Runes are the stuff of demigods;"
            # talk:10200201:"the children of the goddess, Queen Marika. She who is vessel of the Elden Ring."
            # talk:10200202:"Tainted by the strength of their runes, her children warred, but none could become Elden Lord."
            # talk:10200203:"And so grace was extended, to your kind, the Tarnished."
            # talk:10200204:"Listen, the Fingers speak."
            # talk:10200205:""The Greater Will has long renounced the demigods.""
            # talk:10200206:""Tarnished, show no mercy. Have their heads. Take all they have left.""
            # talk:10200207:"...Indeed. But remember one thing."
            # talk:10200208:"The demigods are each and all the direct offspring of Queen Marika."
            # talk:10200209:"Godrick the Grafted was but a distant relation..."
            # talk:10200210:"The runt of the litter, his divine blood sorely diluted."
            assert t102001110_x30(text1=10200200, mode3=1)
        else:
            """State 7,11"""
            # talk:10200500:"Now, go forth."
            # talk:10200501:"Let the words of the Fingers guide you."
            assert t102001110_x30(text1=10200500, mode3=1)
            """State 15"""
            return 0

def t102001110_x42():
    """State 0,1"""
    OpenTranspositionShop(101898, 101949)
    assert not (CheckSpecificPersonMenuIsOpen(18, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 2"""
    return 0

def t102001110_x43():
    """State 0,14"""
    # talk:10200400:"Ah. You have returned. What is it?"
    assert t102001110_x30(text1=10200400, mode3=1)
    """State 1"""
    ClearPreviousMenuSelection()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 16"""
        assert t102001110_x50()
        """State 3"""
        # action:21020002:"About Queen Marika"
        AddTalkListDataIf(not GetEventFlag(11109371), 3, 21020002, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6,13"""
            assert t102001110_x42()
        elif GetTalkListEntryResult() == 2:
            """State 10,15"""
            assert t102001110_x49()
        elif GetTalkListEntryResult() == 3:
            """State 7,11"""
            # talk:10201200:"Queen Marika is the vessel of the Elden Ring, carrier of its vision."
            # talk:10201201:"A god, in truth."
            # talk:10201202:"But after the Elden Ring's shattering, she was imprisoned in the Erdtree."
            # talk:10201203:"A grim punishment for shattering the Order, despite her godhood."
            # talk:10201204:"The Fingers speak..."
            # talk:10201205:""Marika's trespass demanded a heavy sentence.""
            # talk:10201206:""But even in shackles, she remains a god, and the vision's vessel.""
            # talk:10201207:""Confer Great Runes to become Elden Lord, and join Queen Marika as her consort.""
            # talk:10201208:""The Fingers have willed it so.""
            # talk:10201209:"Now, you may go."
            assert t102001110_x30(text1=10201200, mode3=1)
            """State 9"""
            SetEventFlag(11109371, FlagState.On)
        else:
            """State 8,12"""
            # talk:10200500:"Now, go forth."
            # talk:10200501:"Let the words of the Fingers guide you."
            assert t102001110_x30(text1=10200500, mode3=1)
            """State 17"""
            return 0

def t102001110_x44():
    """State 0,1"""
    ClearPreviousMenuSelection()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 16"""
        assert t102001110_x50()
        """State 3"""
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6,14"""
            assert t102001110_x42()
        elif GetTalkListEntryResult() == 2:
            """State 8,15"""
            assert t102001110_x49()
        else:
            """State 7,9"""
            if not GetEventFlag(11109397):
                """State 10,13"""
                # talk:10204300:"Now, go forth."
                # talk:10204301:"Do what you believe is right."
                assert t102001110_x30(text1=10204300, mode3=1)
                """State 12"""
                SetEventFlag(11109397, FlagState.On)
            else:
                """State 11"""
                pass
            """State 17"""
            return 0

def t102001110_x45():
    """State 0,4"""
    if not GetEventFlag(11109396):
        """State 1,6"""
        # talk:10204100:"Heh, heh, heh."
        # talk:10204101:"You'd force this tired old crone to work, even now?"
        # talk:10204102:"A harder taskmaster have I never met."
        assert t102001110_x30(text1=10204100, mode3=1)
        """State 3"""
        SetEventFlag(11109396, FlagState.On)
    else:
        """State 2,7"""
        # talk:10204200:"Don't worry, my dear."
        # talk:10204201:"I'll see it to the end with you, if it please."
        assert t102001110_x30(text1=10204200, mode3=1)
    """State 5"""
    assert t102001110_x44()
    """State 8"""
    return 0

def t102001110_x46():
    """State 0,4"""
    if not GetEventFlag(11109357):
        """State 1,5"""
        # talk:10200300:"Well, well… I see…"
        # talk:10200301:"A remembrance of gold has found its way into your possession."
        # talk:10200302:"Demigods, and even the greater of the champions,"
        # talk:10200303:"are hewn by the Erdtree upon their end, into remembrances."
        # talk:10200304:"They are…valuable indeed."
        # talk:10200305:"These remembrances yet house the power of their former masters."
        # talk:10200306:"And should you wish to wield that same power, well…"
        # talk:10200307:"I will lend you the strength of the Fingers."
        # talk:10200308:"Heh… Do not recoil from my offer."
        # talk:10200309:"The Fingers guide us all. And you Tarnished, you are here to take, are you not?"
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t102001110_x30(text1=10200300, mode3=1)
        """State 3"""
        SetEventFlag(11109357, FlagState.On)
    else:
        """State 2,6"""
        # talk:10200400:"Ah. You have returned. What is it?"
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t102001110_x30(text1=10200400, mode3=1)
    """State 7"""
    assert t102001110_x41()
    """State 8"""
    return 0

def t102001110_x47():
    """State 0,1"""
    if not GetEventFlag(11109386):
        """State 2,18"""
        # talk:10202000:"Well, you managed to return."
        # talk:10202001:"You know what this means. The Erdtree has spurned you."
        # talk:10202002:"The Fingers remain still."
        # talk:10202003:"Shaken by this turn of events, they are busy consulting the Greater Will."
        # talk:10202004:"When they are finished, the Fingers will again offer their guidance."
        # talk:10202005:"But thousands, if not tens of thousands, of moons must first pass."
        # talk:10202006:"No matter for me. But you? How will you ever manage the wait..."
        # talk:10202007:"My, oh, my..."
        assert t102001110_x30(text1=10202000, mode3=1)
        """State 5"""
        SetEventFlag(11109386, FlagState.On)
        SetEventFlag(11109358, FlagState.On)
    elif not GetEventFlag(11109385):
        """State 3,19"""
        # talk:10202100:"It may be thousands upon thousands of moons before the fingers again offer their guidance."
        # talk:10202101:"My, oh, my. Whatever will you do…"
        assert t102001110_x30(text1=10202100, mode3=1)
    else:
        """State 4,20"""
        # talk:10200400:"Ah. You have returned. What is it?"
        assert t102001110_x30(text1=10200400, mode3=1)
    """State 6"""
    ClearPreviousMenuSelection()
    while True:
        """State 7"""
        ClearTalkListData()
        """State 26"""
        assert t102001110_x50()
        """State 8"""
        # action:21020004:"I want to burn the impenetrable thorns"
        AddTalkListDataIf(not GetEventFlag(11109385), 3, 21020004, -1)
        # action:21020003:"How to burn thorns"
        AddTalkListDataIf(GetEventFlag(11109385), 4, 21020003, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 9"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 10"""
        if GetTalkListEntryResult() == 1:
            """State 11,23"""
            assert t102001110_x42()
        elif GetTalkListEntryResult() == 2:
            """State 17,25"""
            assert t102001110_x49()
        elif GetTalkListEntryResult() == 3:
            """State 12,21"""
            # talk:10203000:"Heavens forbid..."
            # talk:10203001:"That is not the domain of mere men."
            # talk:10203002:"The burning of the Erdtree is the first cardinal sin. And you say you seek the power of the Rune of Death, too?"
            # talk:10203003:"The Rune of Death goes by two names; the other is Destined Death."
            # talk:10203004:"The forbidden shadow, plucked from the Golden Order upon its creation…"
            # talk:10203005:"Unleashing the rune now would be unthinkable..."
            # talk:10203006:"The Fingers would never permit it. Nor would the Greater Will."
            # talk:10203007:"..."
            # talk:10203008:"..."
            # talk:10203009:"But here we are..."
            # talk:10203010:"The Fingers, dormant, severing our link to the Greater Will."
            # talk:10203011:"The realm, and all life, in ruins. Impossible events transpire, beyond the ken of the Fingers."
            # talk:10203012:"Who is to say that the cardinal sin must be cardinal forever?"
            # talk:10203013:"Go on. Finish the job."
            # talk:10203014:"Take the course you deem most worthy."
            assert t102001110_x30(text1=10203000, mode3=1)
            """State 15"""
            SetEventFlag(11109385, FlagState.On)
        elif GetTalkListEntryResult() == 4:
            """State 13,22"""
            # talk:10203100:"You must find kindling."
            # talk:10203101:"Only the smoldering flame in the Great Forge of the Giants, on the highest peak in the Lands Between, can burn the Erdtree."
            # talk:10203102:"But special kindling is required to reignite the flame."
            # talk:10203103:"For the flame to burn the Erdtree, a sacrifice is needed. Of one who envisions the flame."
            # talk:10203104:"And can lead you to the Rune of Death."
            assert t102001110_x30(text1=10203100, mode3=1)
            """State 16"""
            SetEventFlag(11109387, FlagState.On)
        else:
            """State 14,24"""
            # talk:10200500:"Now, go forth."
            # talk:10200501:"Let the words of the Fingers guide you."
            assert t102001110_x30(text1=10200500, mode3=1)
            """State 27"""
            return 0

def t102001110_x48():
    """State 0,9"""
    def ExitPause():
        SetEventFlag(11109358, FlagState.On)
    """State 1"""
    ClearPreviousMenuSelection()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 12"""
        assert t102001110_x50()
        """State 3"""
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6,10"""
            assert t102001110_x42()
        elif GetTalkListEntryResult() == 2:
            """State 8,11"""
            assert t102001110_x49()
        else:
            """State 7,13"""
            return 0

def t102001110_x49():
    """State 0,1"""
    OpenChampionsEquipmentShop(101500, 101574)
    assert not (CheckSpecificPersonMenuIsOpen(33, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 2"""
    return 0

def t102001110_x50():
    """State 0,6"""
    # action:21020000:"Receive power from remembrance"
    AddTalkListData(1, 21020000, -1)
    """State 2"""
    if (not GetEventFlag(9104) and not GetEventFlag(9107) and not GetEventFlag(9112) and not GetEventFlag(9116)
        and not GetEventFlag(9118) and not GetEventFlag(9119) and not GetEventFlag(9120) and not GetEventFlag(9130)):
        """State 3"""
        if not GetEventFlag(9182) and not GetEventFlag(9184):
            """State 5"""
            pass
        else:
            """State 4"""
            Label('L0')
            """State 1"""
            # action:21020005:"Receive equipment of champions"
            AddTalkListData(2, 21020005, -1)
    else:
        Goto('L0')
    """State 7"""
    return 0

