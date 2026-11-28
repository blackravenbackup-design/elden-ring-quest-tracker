# -*- coding: utf-8 -*-
def t228006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t228006000_x5(flag1=4103, flag2=4101, flag3=4102, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t228006000_1000():
    """State 0,2,3"""
    assert t228006000_x36()
    """State 1"""
    EndMachine(1000)
    Quit()

def t228006000_1001():
    """State 0,2,3"""
    assert t228006000_x37()
    """State 1"""
    EndMachine(1001)
    Quit()

def t228006000_1101():
    """State 0,2,3"""
    assert t228006000_x38()
    """State 1"""
    EndMachine(1101)
    Quit()

def t228006000_1102():
    """State 0,2,3"""
    t228006000_x39()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t228006000_1103():
    """State 0,2,3"""
    assert t228006000_x40()
    """State 1"""
    EndMachine(1103)
    Quit()

def t228006000_2000():
    """State 0,2,3"""
    assert t228006000_x41()
    """State 1"""
    EndMachine(2000)
    Quit()

def t228006000_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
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

def t228006000_x1():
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

def t228006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t228006000_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t228006000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t228006000_x1()
    else:
        """State 4,7"""
        call = t228006000_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t228006000_x1()
    """State 9"""
    return 0

def t228006000_x4():
    """State 0,1"""
    assert t228006000_x1()
    """State 2"""
    return 0

def t228006000_x5(flag1=4103, flag2=4101, flag3=4102, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t228006000_x22(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t228006000_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t228006000_x6(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t228006000_x9(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t228006000_x13(val1=val1, z1=z1)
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
            call = t228006000_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t228006000_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t228006000_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t228006000_x7(val2=10, val3=12):
    """State 0,1"""
    call = t228006000_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t228006000_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t228006000_x8(flag1=4103, val2=10, val3=12):
    """State 0,8"""
    assert t228006000_x35()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t228006000_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t228006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t228006000_x9(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t228006000_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t228006000_x0(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t228006000_x10(machine1=_, val6=_):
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

def t228006000_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t228006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t228006000_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t228006000_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t228006000_x12():
    """State 0,1"""
    assert t228006000_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t228006000_x13(val1=5, z1=1):
    """State 0,2"""
    assert t228006000_x23()
    """State 1"""
    call = t228006000_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t228006000_x25()
    """State 4"""
    return 0

def t228006000_x14():
    """State 0,1"""
    assert t228006000_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t228006000_x15(val5=12):
    """State 0,1"""
    call = t228006000_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t228006000_x26()
    """State 3"""
    return 0

def t228006000_x16():
    """State 0,1"""
    assert t228006000_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t228006000_x17(val2=10, val3=12):
    """State 0,5"""
    assert t228006000_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t228006000_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t228006000_x28()
    """Unused"""
    """State 6"""
    return 0

def t228006000_x18():
    """State 0,2"""
    call = t228006000_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t228006000_x19():
    """State 0,1"""
    assert t228006000_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t228006000_x20():
    """State 0,1"""
    assert t228006000_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t228006000_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t228006000_x22(flag1=4103, flag2=4101, flag3=4102, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t228006000_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t228006000_x8(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t228006000_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t228006000_x34() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t228006000_x23():
    """State 0,1"""
    assert t228006000_x24()
    """State 2"""
    return 0

def t228006000_x24():
    """State 0,1"""
    assert t228006000_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t228006000_x25():
    """State 0,1"""
    call = t228006000_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t228006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t228006000_x26():
    """State 0,1"""
    call = t228006000_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t228006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t228006000_x27():
    """State 0,1"""
    call = t228006000_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t228006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t228006000_x28():
    """State 0,1"""
    call = t228006000_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t228006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t228006000_x29(text3=22801300, flag9=1036419209, mode5=1):
    """State 0,5"""
    assert t228006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:22801300:"Then I suppose it's time."
    # talk:22801301:"Farewell, Lobo. My faithful wolf, my better half."
    # talk:22801302:"I will go with the Tarnished. So that our journey will not have been in vain."
    # talk:22801303:"Forgive me, Lobo."
    TalkToPlayer(text3, -1, -1, 0)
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

def t228006000_x30(text2=_, mode4=1):
    """State 0,4"""
    assert t228006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t228006000_x31(text1=_, mode3=1):
    """State 0,4"""
    assert t228006000_x32() and CheckSpecificPersonTalkHasEnded(0)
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

def t228006000_x32():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t228006000_x33():
    """State 0,1"""
    assert t228006000_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t228006000_x34():
    """State 0,1"""
    assert t228006000_x1()
    """State 2"""
    return 0

def t228006000_x35():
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

def t228006000_x36():
    """State 0,1"""
    if GetEventFlag(4105):
        """State 3"""
        assert t228006000_x42()
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t228006000_x37():
    """State 0,1"""
    # talk:22880300:"There is no meaning in a fight, lest it serve a greater duty."
    assert t228006000_x31(text1=22880300, mode3=1)
    """State 2"""
    return 0

def t228006000_x38():
    """State 0,5"""
    if not GetEventFlag(1036412701):
        """State 2,1"""
        SetEventFlag(1036412701, FlagState.On)
        """State 7"""
        # talk:22880000:"Ngh!"
        assert t228006000_x31(text1=22880000, mode3=1)
    elif not GetEventFlag(1036412702):
        """State 4,6"""
        SetEventFlag(1036412702, FlagState.On)
        """State 8"""
        # talk:22880100:"Stop, now."
        # talk:22880101:"And I'll consider that a simple mishap."
        assert t228006000_x31(text1=22880100, mode3=1)
    else:
        """State 3"""
        pass
    """State 9"""
    return 0

def t228006000_x39():
    """State 0,2"""
    if not GetEventFlag(1036419203):
        """State 3,5"""
        SetEventFlag(1036419203, FlagState.On)
        """State 6"""
        # talk:22880200:"Are all you Tarnished the same?"
        # talk:22880201:"Was taking my other half not enough for you?"
        assert t228006000_x31(text1=22880200, mode3=1)
    else:
        """State 4"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 7"""
    return 0

def t228006000_x40():
    """State 0,1"""
    # talk:22880400:"Ohh...Phillia"
    # talk:22880401:"Take...the birthing...droplet..."
    assert t228006000_x31(text1=22880400, mode3=1)
    """State 2"""
    return 0

def t228006000_x41():
    """State 0,9"""
    # actionbutton:6000:"Talk"
    call = t228006000_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000)
    if call.Done():
        pass
    elif GetEventFlag(1036419209) and not GetEventFlag(1036419210) and not GetEventFlag(1036412703):
        Goto('L0')
    elif GetEventFlag(1036419209) and not GetEventFlag(1036419210):
        Goto('L1')
    """State 12"""
    return 0
    """State 6"""
    Label('L0')
    """State 7"""
    SetEventFlag(1036419210, FlagState.On)
    assert GetCurrentStateElapsedTime() > 2
    """State 2"""
    SetEventFlag(1036419211, FlagState.On)
    """State 3,10"""
    # talk:22801400:"Call upon me when needed."
    # talk:22801401:"And I will fight at your side."
    call = t228006000_x31(text1=22801400, mode3=1)
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    if call.Done() and CheckSpecificPersonTalkHasEnded(2):
        pass
    elif GetDistanceToPlayer() > 105:
        """State 11"""
        assert t228006000_x1()
    """State 4"""
    SetUpdateDistance(17)
    """State 5"""
    Quit()
    """State 1"""
    Label('L1')
    """State 8"""
    Quit()

def t228006000_x42():
    """State 0,1"""
    if not GetEventFlag(1036419205):
        """State 2,6"""
        def WhilePaused():
            RequestAnimation(20020, -1)
        assert t228006000_x43()
    elif not GetEventFlag(1036419208) and not GetEventFlag(1036419207):
        """State 3,7"""
        def WhilePaused():
            RequestAnimation(20020, -1)
        assert t228006000_x44()
    elif GetEventFlag(1036419208) and not GetEventFlag(1036419207):
        """State 4,8"""
        def WhilePaused():
            RequestAnimation(20020, -1)
        assert t228006000_x45()
        """State 10"""
        Label('L0')
        def WhilePaused():
            GiveSpEffectToSelf(9625)
        def ExitPause():
            SetEventFlag(1036412703, FlagState.Off)
        assert t228006000_x46()
    else:
        """State 5,9"""
        # talk:22801300:"Then I suppose it's time."
        # talk:22801301:"Farewell, Lobo. My faithful wolf, my better half."
        # talk:22801302:"I will go with the Tarnished. So that our journey will not have been in vain."
        # talk:22801303:"Forgive me, Lobo."
        def WhilePaused():
            RequestAnimation(20020, -1)
        assert t228006000_x29(text3=22801300, flag9=1036419209, mode5=1)
        Goto('L0')
    """State 11"""
    return 0

def t228006000_x43():
    """State 0,1"""
    if not GetEventFlag(1036419206):
        """State 2,16"""
        # talk:22800100:"Foul Tarnished, what do you want?"
        # talk:22800101:"I told the all-hearing brute."
        # talk:22800102:"That I possess no such medallion."
        # talk:22800103:"Or have you come to take more from me?"
        # talk:22800104:"Was my other half not enough?"
        assert t228006000_x30(text2=22800100, mode4=1)
    else:
        """State 3,17"""
        # talk:22800200:"I told the all-hearing brute already."
        # talk:22800201:"That I possess no such medallion."
        # talk:22800202:"Or have you come to take more from me?"
        # talk:22800203:"Was my other half not enough?"
        assert t228006000_x30(text2=22800200, mode4=1)
    """State 13"""
    # eventflag:400130:lot:101300:Haligtree Secret Medallion (Right)
    if GetEventFlag(400130):
        """State 14,4"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 5"""
        # action:22281000:"Show the secret medallion"
        AddTalkListData(1, 22281000, -1)
        # action:22281001:"Don't show it"
        AddTalkListData(2, 22281001, -1)
        """State 6"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 7"""
        if GetTalkListEntryResult() == 1:
            """State 8,18"""
            # talk:22801000:"Oh...do you speak true?"
            # talk:22801001:"So old Albus entrusted his medallion to you."
            # talk:22801002:"..."
            # talk:22801003:"Then I've no choice. But to trust that this was his dying will."
            # talk:22801004:"Let's try again. I'm Latenna. An Albinauric, the same as Old Albus."
            # talk:22801005:"My apologies for my coarse words earlier."
            # talk:22801006:"I presumed the worst, seeing that you were another Tarnished, like that all-hearing brute."
            # talk:22801007:"I hope that you will forgive me."
            assert t228006000_x30(text2=22801000, mode4=1)
            """State 10"""
            SetEventFlag(1036419205, FlagState.On)
        elif GetTalkListEntryResult() == 2:
            """State 9"""
            Label('L0')
            """State 11"""
            SetEventFlag(1036419206, FlagState.On)
        else:
            """State 12"""
            pass
    else:
        """State 15"""
        Goto('L0')
    """State 19"""
    return 0

def t228006000_x44():
    """State 0,10"""
    # talk:22801100:"Mm, the medallion is better off in your hands, anyway."
    # talk:22801101:"Would you consider doing me a great service?"
    # talk:22801102:"I must go back."
    # talk:22801103:"There is something that I must do, even if I must say farewell to my wolf, Lobo."
    # talk:22801104:"Will you show me the way? To the land of Miquella's Haligtree."
    # talk:22801105:"If you accept, I would gladly apprise you."
    # talk:22801106:"Of the whereabouts of the medallion's other half."
    assert t228006000_x30(text2=22801100, mode4=1)
    """State 1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:22281002:"Hear her request"
    AddTalkListData(1, 22281002, -1)
    # action:22281003:"Refuse"
    AddTalkListData(2, 22281003, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,11"""
        # talk:22801200:"Thank you kindly."
        # talk:22801201:"They say the other half of the medallion is beyond the forbidden lands north of the Erdtree."
        # talk:22801202:"In Castle Sol, on the Mountaintops of the Giants, accessible by the Grand Lift of Rold."
        assert t228006000_x30(text2=22801200, mode4=1)
        """State 7"""
        SetEventFlag(1036419207, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 6,12"""
        # talk:22801500:"Well..."
        # talk:22801501:"I understand. You must have your own duty to fulfil."
        # talk:22801502:"But please, allow me to say my piece."
        # talk:22801503:"Even if you cannot take me, old Albus wished I relay to you the following:"
        # talk:22801504:"The other half of the medallion can be found beyond the forbidden lands north of the Erdtree."
        # talk:22801505:"In Castle Sol, on the Mountaintops of the Giants, accessible by the Grand Lift of Rold."
        assert t228006000_x30(text2=22801500, mode4=1)
        """State 8"""
        SetEventFlag(1036419208, FlagState.On)
    else:
        """State 9"""
        pass
    """State 13"""
    return 0

def t228006000_x45():
    """State 0,9"""
    # talk:22801600:"If you seek the other half of the medallion, they say it's beyond the forbidden lands north of the Erdtree."
    # talk:22801601:"In Castle Sol, on the Mountaintops of the Giants, accessible by the Grand Lift of Rold."
    assert t228006000_x30(text2=22801600, mode4=1)
    """State 1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:22281004:"Hear her request after all"
    AddTalkListData(1, 22281004, -1)
    # action:22281005:"Leave"
    AddTalkListData(2, 22281005, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,10"""
        # talk:22801700:"My thanks..."
        # talk:22801701:"You'll lead me then, to the land of Miquella's Haligtree."
        # talk:22801702:"Farewell, Lobo. My faithful wolf, my better half."
        # talk:22801703:"I will go with the Tarnished. So that our journey will not have been in vain."
        # talk:22801704:"Forgive me, Lobo."
        assert t228006000_x30(text2=22801700, mode4=1)
        """State 7"""
        SetEventFlag(1036419207, FlagState.On)
        """State 8"""
        SetEventFlag(1036419209, FlagState.On)
    else:
        """State 6"""
        pass
    """State 11"""
    return 0

def t228006000_x46():
    """State 0,3"""
    if not GetEventFlag(1036419209):
        """State 2"""
        pass
    else:
        """State 1,6"""
        SetEventFlag(1036412703, FlagState.On)
        SetUpdateDistance(100)
        """State 4"""
        def WhilePaused():
            RequestAnimation(20014, -1)
        assert DoesSelfHaveSpEffect(35)
        """State 5,7"""
        SetEventFlag(1036412703, FlagState.Off)
    """State 8"""
    return 0

