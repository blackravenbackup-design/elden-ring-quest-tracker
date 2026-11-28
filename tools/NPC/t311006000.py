# -*- coding: utf-8 -*-
def t311006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t311006000_x6(flag3=3403, flag4=3401, flag5=3402, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t311006000_1000():
    """State 0,2,3"""
    assert t311006000_x38()
    """State 1"""
    EndMachine(1000)
    Quit()

def t311006000_1001():
    """State 0,2,3"""
    assert t311006000_x39()
    """State 1"""
    EndMachine(1001)
    Quit()

def t311006000_1101():
    """State 0,2,3"""
    assert t311006000_x40()
    """State 1"""
    EndMachine(1101)
    Quit()

def t311006000_1102():
    """State 0,2,3"""
    t311006000_x41()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t311006000_1103():
    """State 0,2,3"""
    assert t311006000_x42()
    """State 1"""
    EndMachine(1103)
    Quit()

def t311006000_x0(actionbutton1=6000, flag7=6001, flag12=6000, flag13=6000, flag14=6000, flag15=6000, flag6=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag7) or GetEventFlag(flag12) or GetEventFlag(flag13) or GetEventFlag(flag14) or
                GetEventFlag(flag15))
        """State 4"""
        assert not GetEventFlag(flag6)
        """State 2"""
        if (GetEventFlag(flag6) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag7) and not GetEventFlag(flag12) and not GetEventFlag(flag13)
            and not GetEventFlag(flag14) and not GetEventFlag(flag15))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t311006000_x1():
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

def t311006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t311006000_x3(lot1=100600):
    """State 0,1"""
    # lot:100600:Sacrificial Twig
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t311006000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t311006000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t311006000_x1()
    else:
        """State 4,7"""
        call = t311006000_x35()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t311006000_x1()
    """State 9"""
    return 0

def t311006000_x5():
    """State 0,1"""
    assert t311006000_x1()
    """State 2"""
    return 0

def t311006000_x6(flag3=3403, flag4=3401, flag5=3402, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t311006000_x23(flag3=flag3, flag4=flag4, flag5=flag5, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9,
                              flag10=flag10, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t311006000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t311006000_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag6=6000, flag7=6001, flag8=6000,
                  flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t311006000_x10(actionbutton1=actionbutton1, flag6=flag6, flag7=flag7, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t311006000_x14(val1=val1, z1=z1)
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
            call = t311006000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t311006000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t311006000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t311006000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t311006000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t311006000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t311006000_x9(flag3=3403, val2=10, val3=12):
    """State 0,8"""
    assert t311006000_x37()
    """State 1"""
    if GetEventFlag(flag3):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t311006000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t311006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t311006000_x10(actionbutton1=6000, flag6=6000, flag7=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t311006000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t311006000_x0(actionbutton1=actionbutton1, flag7=flag7, flag12=6000, flag13=6000, flag14=6000,
                flag15=6000, flag6=flag6))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t311006000_x11(machine1=_, val6=_):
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

def t311006000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t311006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t311006000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t311006000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t311006000_x13():
    """State 0,1"""
    assert t311006000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t311006000_x14(val1=5, z1=1):
    """State 0,2"""
    assert t311006000_x24()
    """State 1"""
    call = t311006000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t311006000_x26()
    """State 4"""
    return 0

def t311006000_x15():
    """State 0,1"""
    assert t311006000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t311006000_x16(val5=12):
    """State 0,1"""
    call = t311006000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t311006000_x27()
    """State 3"""
    return 0

def t311006000_x17():
    """State 0,1"""
    assert t311006000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t311006000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t311006000_x37()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t311006000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t311006000_x29()
    """Unused"""
    """State 6"""
    return 0

def t311006000_x19():
    """State 0,2"""
    call = t311006000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t311006000_x20():
    """State 0,1"""
    assert t311006000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t311006000_x21():
    """State 0,1"""
    assert t311006000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t311006000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t311006000_x23(flag3=3403, flag4=3401, flag5=3402, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t311006000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag3):
            """State 3"""
            Label('L0')
            call = t311006000_x9(flag3=flag3, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag4) or GetEventFlag(flag5):
            """State 2"""
            call = t311006000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag3):
                Goto('L0')
            elif not GetEventFlag(flag4) and not GetEventFlag(flag5):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t311006000_x36() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t311006000_x24():
    """State 0,1"""
    assert t311006000_x25()
    """State 2"""
    return 0

def t311006000_x25():
    """State 0,1"""
    assert t311006000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t311006000_x26():
    """State 0,1"""
    call = t311006000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t311006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t311006000_x27():
    """State 0,1"""
    call = t311006000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t311006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t311006000_x28():
    """State 0,1"""
    call = t311006000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t311006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t311006000_x29():
    """State 0,1"""
    call = t311006000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t311006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t311006000_x30(text5=_, flag11=_, mode6=1):
    """State 0,5"""
    assert t311006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text5, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag11, FlagState.On)
    """State 6"""
    return 0

def t311006000_x31(text4=_, mode5=1):
    """State 0,4"""
    assert t311006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode5 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t311006000_x32(text1=_, flag1=_, mode4=1):
    """State 0,5"""
    assert t311006000_x34() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t311006000_x33(text3=_, mode3=1):
    """State 0,4"""
    assert t311006000_x34() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 1)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t311006000_x34():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t311006000_x35():
    """State 0,1"""
    assert t311006000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t311006000_x36():
    """State 0,1"""
    assert t311006000_x1()
    """State 2"""
    return 0

def t311006000_x37():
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

def t311006000_x38():
    """State 0,1"""
    if GetEventFlag(3405):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t311006000_x43()
    elif GetEventFlag(3407):
        """State 5"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t311006000_x49()
    elif GetEventFlag(3408):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t311006000_x47()
    else:
        """State 2"""
        pass
    """State 6"""
    return 0

def t311006000_x39():
    """State 0,1"""
    if GetEventFlag(3405):
        """State 3"""
        # talk:31180300:"And now even your ilk have complicated matters."
        assert t311006000_x33(text3=31180300, mode3=1)
    elif GetEventFlag(3407):
        """State 5"""
        # talk:31180400:"Please, enlighten me."
        # talk:31180401:"What was the purpose of such folly?"
        assert t311006000_x33(text3=31180400, mode3=1)
    elif GetEventFlag(3408):
        """State 4"""
        # talk:31181300:"I will not rest until they are eliminated."
        assert t311006000_x33(text3=31181300, mode3=1)
    else:
        """State 2"""
        pass
    """State 6"""
    return 0

def t311006000_x40():
    """State 0,1"""
    if GetEventFlag(3405) or GetEventFlag(3407):
        """State 3"""
        # talk:31180000:"Ugh!"
        # talk:31180100:"What's this about?"
        # talk:31180101:"We need not fight, I assure you."
        assert t311006000_x48(text1=31180000, text2=31180100, flag1=1043312700, flag2=1043312701)
    elif GetEventFlag(3408):
        """State 4"""
        # talk:31181000:"Ugh!"
        # talk:31181100:"What's the matter?"
        # talk:31181101:"Cease this at once."
        assert t311006000_x48(text1=31181000, text2=31181100, flag1=1045342710, flag2=1045342711)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t311006000_x41():
    """State 0,2"""
    if GetEventFlag(3405) or GetEventFlag(3407):
        """State 4"""
        if not GetEventFlag(1043319202):
            """State 7"""
            # talk:31180200:"I haven't a clue what's got into you,"
            # talk:31180201:"but as Lord of this castle, I will stand for it no longer!"
            assert t311006000_x32(text1=31180200, flag1=1043319202, mode4=1)
        else:
            """State 3"""
            Label('L0')
    elif GetEventFlag(3408):
        """State 6"""
        SetEventFlag(1045349256, FlagState.On)
        """State 5"""
        if not GetEventFlag(1045349252):
            """State 8"""
            # talk:31181200:"Ah, now I see!"
            # talk:31181201:"You had a hand in Irina's undoing!"
            # talk:31181202:"What could she have done to deserve that?"
            assert t311006000_x32(text1=31181200, flag1=1045349252, mode4=1)
        else:
            Goto('L0')
    else:
        Goto('L0')
    """State 1"""
    Quit()
    """Unused"""
    """State 9"""
    return 0

def t311006000_x42():
    """State 0,1"""
    if GetEventFlag(3405):
        """State 3"""
        # talk:31180500:"Please forgive me, Lord Godrick."
        assert t311006000_x33(text3=31180500, mode3=1)
    elif GetEventFlag(3407):
        """State 5"""
        # talk:31180600:"No, not here, not yet…"
        # talk:31180601:"Forgive me, Iri…na…"
        assert t311006000_x33(text3=31180600, mode3=1)
    elif GetEventFlag(3408):
        """State 4"""
        # talk:31181400:"Forgive me, Irina…"
        # talk:31181401:"I will join you soon enough…"
        assert t311006000_x33(text3=31181400, mode3=1)
    else:
        """State 2"""
        pass
    """State 6"""
    return 0

def t311006000_x43():
    """State 0,1"""
    if GetEventFlag(1043319206):
        """State 3"""
        assert t311006000_x45()
    else:
        """State 2"""
        assert t311006000_x44()
    """State 4"""
    return 0

def t311006000_x44():
    """State 0,1"""
    if not GetEventFlag(1043319205):
        """State 2"""
        # talk:31100100:"Ah, there's a face I've not seen before."
        # talk:31100101:"I'm Edgar, warden of this castle as ordained by Lord Godrick himself."
        # talk:31100102:"But you can see how things have turned out."
        # talk:31100103:"The menials have all rebelled."
        # talk:31100104:"They gave me good service, or so I thought,\nbut it seems it was all an act."
        # talk:31100105:"Foul creatures, as it's said.\nAnd true enough they're foul inside and out."
        # talk:31100106:"I'm sorry to disappoint you,"
        # talk:31100107:"But whatever you've come here to do,\nI'm afraid Castle Morne won't hold much longer."
        # talk:31100108:"Take this, by way of apology."
        assert t311006000_x30(text5=31100100, flag11=1043319205, mode6=1)
        """State 5"""
        # lot:100600:Sacrificial Twig
        assert t311006000_x3(lot1=100600)
    else:
        """State 3"""
        # talk:31100200:"Now then, away with you."
        # talk:31100201:"You've no reason to risk your neck dawdling here, eh."
        assert t311006000_x31(text4=31100200, mode5=1)
    """State 4"""
    assert t311006000_x46()
    """State 6"""
    return 0

def t311006000_x45():
    """State 0,1"""
    # talk:31100400:"If you see Irina, do tell her."
    # talk:31100401:"That her father will come for her, once he's fulfilled his duty."
    assert t311006000_x31(text4=31100400, mode5=1)
    """State 2"""
    return 0

def t311006000_x46():
    """State 0,7"""
    # goods:8131:Irina's Letter
    if ComparePlayerInventoryNumber(ItemType.Goods, 8131, CompareType.GreaterOrEqual, 1, False):
        """State 5"""
        ClearPreviousMenuSelection()
        """State 1"""
        ClearTalkListData()
        """State 2"""
        # action:23111000:"Deliver Irina's Letter"
        AddTalkListData(1, 23111000, -1)
        # action:23111001:"Don't give the letter"
        AddTalkListData(2, 23111001, -1)
        """State 3"""
        OpenConversationChoicesMenu(0)
        """State 4"""
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 6"""
        if GetTalkListEntryResult() == 1:
            """State 8"""
            # goods:8131:Irina's Letter
            PlayerEquipmentQuantityChange(ItemType.Goods, 8131, -1)
            """State 9"""
            SetEventFlag(1043319206, FlagState.On)
            """State 10"""
            # talk:31100300:"I see, from Irina..."
            # talk:31100301:"Thank you. I'm in your debt."
            # talk:31100302:"But I can't leave yet."
            # talk:31100303:"Even if the castle should fall, as commander, I must remain."
            # talk:31100304:"To ensure the treasured sword of Morne does not fall into the wrong hands."
            assert t311006000_x31(text4=31100300, mode5=1)
        else:
            pass
    else:
        pass
    """State 11"""
    return 0

def t311006000_x47():
    """State 0,3"""
    SetEventFlag(1045349256, FlagState.On)
    """State 1"""
    if not GetEventFlag(1045349255):
        """State 4"""
        # talk:31102000:"Irina..."
        # talk:31102001:"How could this be…"
        # talk:31102002:"My daughter deserved better…"
        # talk:31102003:"The fault lies...with me."
        # talk:31102004:"I chose duty over my daughter's safety."
        # talk:31102005:"And that is how fate has answered…"
        assert t311006000_x30(text5=31102000, flag11=1045349255, mode6=1)
        """State 2"""
        SetEventFlag(1045349215, FlagState.On)
    else:
        """State 5"""
        # talk:31102100:"I'll find them."
        # talk:31102101:"The foul wretches responsible for this."
        # talk:31102102:"I'll hunt them down, and exterminate every last one of them."
        # talk:31102103:"Rest assured, Irina. It will be done."
        assert t311006000_x31(text4=31102100, mode5=1)
    """State 6"""
    return 0

def t311006000_x48(text1=_, text2=_, flag1=_, flag2=_):
    """State 0,1"""
    if not GetEventFlag(flag1):
        """State 3"""
        assert t311006000_x32(text1=text1, flag1=flag1, mode4=1)
    elif not GetEventFlag(flag2):
        """State 4"""
        assert t311006000_x32(text1=text2, flag1=flag2, mode4=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t311006000_x49():
    """State 0,1"""
    if not GetEventFlag(1043319207):
        """State 2"""
        # talk:31101000:"I'm in your debt."
        # talk:31101001:"For keeping the sword from those fallen creatures."
        # talk:31101002:"I'm no longer bound by duty."
        # talk:31101003:"Once I've rescued Irina, I will spend my remaining days with her."
        assert t311006000_x30(text5=31101000, flag11=1043319207, mode6=1)
    else:
        """State 3"""
        # talk:31101100:"Thanks to you, I will be reunited with Irina."
        # talk:31101101:"And devote my remaining days to her."
        # talk:31101102:"Irina has a gentle nature, though."
        # talk:31101103:"I only hope it remains intact."
        assert t311006000_x31(text4=31101100, mode5=1)
    """State 4"""
    return 0

