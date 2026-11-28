# -*- coding: utf-8 -*-
def t414002101_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t414002101_x7(flag10=6000, flag11=6000, flag12=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag13=6000, flag14=6001, flag15=6000, flag16=6000, flag17=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1)
    Quit()

def t414002101_1000():
    """State 0,2,3"""
    assert t414002101_x36()
    """State 1"""
    EndMachine(1000)
    Quit()

def t414002101_2000():
    """State 0,2,3"""
    assert t414002101_x46()
    """State 1"""
    EndMachine(2000)
    Quit()

def t414002101_x0(actionbutton1=6000, flag14=6001, flag18=6000, flag19=6000, flag20=6000, flag21=6000, flag13=_):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag14) or GetEventFlag(flag18) or GetEventFlag(flag19) or GetEventFlag(flag20) or
                GetEventFlag(flag21))
        """State 4"""
        assert not GetEventFlag(flag13)
        """State 2"""
        if (GetEventFlag(flag13) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag14) and not GetEventFlag(flag18) and not GetEventFlag(flag19)
            and not GetEventFlag(flag20) and not GetEventFlag(flag21))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t414002101_x1():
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

def t414002101_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t414002101_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t414002101_x4(action1=_):
    """State 0,1"""
    OpenGenericDialog(DialogBoxType.CenterBottom1, action1, DialogResult.Left, DialogBoxStyle.OrnateNoOptions, 1)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    return 0

def t414002101_x5(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t414002101_x21()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t414002101_x1()
    else:
        """State 4,7"""
        call = t414002101_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t414002101_x1()
    """State 9"""
    return 0

def t414002101_x6():
    """State 0,1"""
    assert t414002101_x1()
    """State 2"""
    return 0

def t414002101_x7(flag10=6000, flag11=6000, flag12=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag13=6000, flag14=6001, flag15=6000, flag16=6000, flag17=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t414002101_x24(flag10=flag10, flag11=flag11, flag12=flag12, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag13=flag13, flag14=flag14, flag15=flag15,
                              flag16=flag16, flag17=flag17, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t414002101_x23()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t414002101_x8(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag13=6000, flag14=6001, flag15=6000,
                  flag16=6000, flag17=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t414002101_x11(actionbutton1=actionbutton1, flag13=flag13, flag14=flag14, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t414002101_x15(val1=val1, z1=z1)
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
        elif GetEventFlag(flag17):
            Goto('L0')
        elif GetEventFlag(flag15) and not GetEventFlag(flag16) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t414002101_x17(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t414002101_x28() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t414002101_x13(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t414002101_x9(val2=10, val3=12):
    """State 0,1"""
    call = t414002101_x19(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t414002101_x5(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t414002101_x10(flag10=6000, val2=10, val3=12):
    """State 0,8"""
    assert t414002101_x34()
    """State 1"""
    if GetEventFlag(flag10):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t414002101_x22()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t414002101_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t414002101_x11(actionbutton1=6000, flag13=6000, flag14=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t414002101_x12(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t414002101_x0(actionbutton1=actionbutton1, flag14=flag14, flag18=6000, flag19=6000, flag20=6000,
                flag21=6000, flag13=flag13))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t414002101_x12(machine1=_, val6=_):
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

def t414002101_x13(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t414002101_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t414002101_x14()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t414002101_x29()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t414002101_x14():
    """State 0,1"""
    assert t414002101_x12(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t414002101_x15(val1=5, z1=1):
    """State 0,2"""
    assert t414002101_x25()
    """State 1"""
    call = t414002101_x16()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t414002101_x27()
    """State 4"""
    return 0

def t414002101_x16():
    """State 0,1"""
    assert t414002101_x12(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t414002101_x17(val5=12):
    """State 0,1"""
    call = t414002101_x18()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t414002101_x28()
    """State 3"""
    return 0

def t414002101_x18():
    """State 0,1"""
    assert t414002101_x12(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t414002101_x19(val2=10, val3=12):
    """State 0,5"""
    assert t414002101_x34()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t414002101_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t414002101_x30()
    """Unused"""
    """State 6"""
    return 0

def t414002101_x20():
    """State 0,2"""
    call = t414002101_x12(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t414002101_x21():
    """State 0,1"""
    assert t414002101_x12(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t414002101_x22():
    """State 0,1"""
    assert t414002101_x12(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t414002101_x23():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t414002101_x24(flag10=6000, flag11=6000, flag12=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag13=6000, flag14=6001, flag15=6000, flag16=6000, flag17=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t414002101_x8(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag13=flag13, flag14=flag14, flag15=flag15, flag16=flag16, flag17=flag17, z1=z1,
                             z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag10):
            """State 3"""
            Label('L0')
            call = t414002101_x10(flag10=flag10, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag10):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag11) or GetEventFlag(flag12):
            """State 2"""
            call = t414002101_x9(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag10):
                Goto('L0')
            elif not GetEventFlag(flag11) and not GetEventFlag(flag12):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t414002101_x33() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t414002101_x25():
    """State 0,1"""
    assert t414002101_x26()
    """State 2"""
    return 0

def t414002101_x26():
    """State 0,1"""
    assert t414002101_x12(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t414002101_x27():
    """State 0,1"""
    call = t414002101_x12(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t414002101_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t414002101_x28():
    """State 0,1"""
    call = t414002101_x12(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t414002101_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t414002101_x29():
    """State 0,1"""
    call = t414002101_x12(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t414002101_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t414002101_x30():
    """State 0,1"""
    call = t414002101_x12(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t414002101_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t414002101_x31(text1=_, flag1=_, mode3=1):
    """State 0,5"""
    assert t414002101_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode3 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
    """State 6"""
    return 0

def t414002101_x32():
    """State 0,1"""
    assert t414002101_x12(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t414002101_x33():
    """State 0,1"""
    assert t414002101_x1()
    """State 2"""
    return 0

def t414002101_x34():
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

def t414002101_x35(action2=24140000, action3=24140001):
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:24140000:"Give scorpion stew"
    AddTalkListData(1, action2, -1)
    # action:24140001:"Leave"
    AddTalkListData(2, action3, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,8"""
        return 0
    elif GetTalkListEntryResult() == 2:
        """State 6,9"""
        return 1
    else:
        """State 7,10"""
        return 2

def t414002101_x36():
    """State 0,1"""
    if GetEventFlag(4365):
        """State 2,12"""
        call = t414002101_x41()
        def WhilePaused():
            RequestAnimation(90300, -1)
        if call.Done():
            pass
        elif GetEventFlag(2046422702):
            """State 7,13"""
            assert t414002101_x2()
    elif GetEventFlag(4366):
        """State 3,10"""
        call = t414002101_x37()
        if call.Done():
            pass
        elif GetEventFlag(2048452702):
            """State 8,14"""
            assert t414002101_x2()
    elif GetEventFlag(4368):
        """State 4,11"""
        call = t414002101_x38()
        if call.Done():
            pass
        elif GetEventFlag(2048452702):
            """State 9,15"""
            assert t414002101_x2()
    else:
        """State 5"""
        """State 6"""
        pass
    """State 16"""
    return 0

def t414002101_x37():
    """State 0,1"""
    if not GetEventFlag(4927):
        """State 2,4"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t414002101_x42()
    else:
        """State 3,5"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t414002101_x43()
    """State 6"""
    return 0

def t414002101_x38():
    """State 0,1"""
    if GetEventFlag(21019215):
        """State 2,5"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t414002101_x40()
    else:
        """State 3,4"""
        def WhilePaused():
            RequestAnimation(90310, -1)
        assert t414002101_x39()
    """State 6"""
    return 0

def t414002101_x39():
    """State 0,1"""
    if not GetEventFlag(21019210):
        """State 2,8"""
        # talk:114090000:"What cruelty's this..."
        # talk:114090001:"Who would rob me of my one vital purpose?"
        # talk:114090002:"Am I so feeble, witless, dull of blade..."
        # talk:114090003:"That vengeance was never to have been mine?"
        assert t414002101_x31(text1=114090000, flag1=21019210, mode3=1)
    elif not GetEventFlag(21019211):
        """State 3,6"""
        # talk:114100000:"O mother, O most cherished wife and child."
        # talk:114100001:"It seems vengeance was not mine to enact."
        # talk:114100002:"Where now should I point my tired blade..."
        assert t414002101_x31(text1=114100000, flag1=21019211, mode3=1)
        """State 5"""
        SetEventFlag(21019225, FlagState.On)
    else:
        """State 4,7"""
        # talk:114101000:"Where now should I point my tired blade..."
        assert t414002101_x31(text1=114101000, flag1=21019212, mode3=1)
    """State 9"""
    return 0

def t414002101_x40():
    """State 0,1"""
    if not GetEventFlag(21019207):
        """State 2,7"""
        # talk:114070000:"We meet again I see, comrade-in-arms."
        # talk:114070001:"Upon his end, did you see Messmer's face?"
        # talk:114070002:"Twas sublime—a very tangle of snakes!"
        # talk:114070003:"To think he dared to call us savages."
        # talk:114070004:"When he himself was most base of all."
        # talk:114070005:"Ha ha ha ha!"
        assert t414002101_x31(text1=114070000, flag1=21019207, mode3=1)
    elif not GetEventFlag(21019208):
        """State 3,8"""
        # talk:114080000:"To say the least, I am to you indebted."
        # talk:114080001:"Yet unquenched remains my thirst for revenge."
        # talk:114080002:"The death of Messmer was merely the start."
        # talk:114080003:"Now comes the piper to collect from Marika, her offspring, and all the Erdtree's denizens..."
        # talk:114080004:"In vengeance for the flames, my blade I wield..."
        # talk:114080005:"If Miquella's redemption soothes the ache...that throbs within, demanding blessed vengeance..."
        # talk:114080006:"Then I wish not to be by him redeemed."
        assert t414002101_x31(text1=114080000, flag1=21019208, mode3=1)
        """State 5"""
        SetEventFlag(21019216, FlagState.On)
        """State 6"""
        SetEventFlag(4892, FlagState.Off)
    else:
        """State 4,9"""
        # talk:114081000:"If Miquella's redemption soothes the ache...that throbs within, demanding blessed vengeance..."
        # talk:114081001:"Then I wish not to be by him redeemed."
        assert t414002101_x31(text1=114081000, flag1=21019209, mode3=1)
    """State 10"""
    return 0

def t414002101_x41():
    """State 0,1"""
    if not GetEventFlag(2046429205):
        """State 2,13"""
        # talk:114010000:"Fie, another? Treading the heels of Miquella?"
        # talk:114010001:"Then, as that woman would surely say, we are in our purposes well aligned..."
        # talk:114010002:"But understand—your kind are not forgiven."
        # talk:114010003:"The Erdtree is my peoples' enemy—By Marika long betray'd, set aflame."
        # talk:114010004:"I believe Miquella's apologies, when he says our delivery will come..."
        # talk:114010005:"But never will I see your kind as worthy."
        assert t414002101_x31(text1=114010000, flag1=2046429205, mode3=1)
        """State 5"""
        SetEventFlag(2046429210, FlagState.On)
    elif not GetEventFlag(2046429206):
        """State 3,15"""
        # talk:114020000:"And yet, my oath I cannot overlook."
        # talk:114020001:"If Miquella it is whom you would seek, then comrade, allow me to give you this."
        # talk:114020002:"These are the sites of the crosses I've found."
        # talk:114020003:"I urge you, follow after Miquella."
        # talk:114020004:"As long as you abide by his footfalls, you will be no enemy to me."
        assert t414002101_x31(text1=114020000, flag1=2046429206, mode3=1)
        """State 6"""
        SetEventFlag(2046429211, FlagState.On)
        """State 10"""
        SetEventFlag(2046422701, FlagState.On)
        """State 7"""
        SetEventFlag(2046422707, FlagState.On)
        """State 8"""
        SetUpdateDistance(30)
        """State 12"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 11"""
        SetEventFlag(2046422701, FlagState.Off)
        """State 16"""
        # lot:106100:Cross Map
        assert t414002101_x3(lot1=106100)
    elif GetEventFlag(2046422700):
        """State 9,17"""
        assert t414002101_x47(flag4=2046429218, flag5=2046429220, flag6=2046422700, flag7=2046422701)
    else:
        """State 4,14"""
        # talk:114021000:"I urge you, follow after Miquella."
        # talk:114021001:"As long as you abide by his footfalls, you will be no enemy to me."
        assert t414002101_x31(text1=114021000, flag1=2046429207, mode3=1)
        """State 18"""
        assert t414002101_x48(flag1=2046429217, flag2=2046429219, flag3=2046422700)
    """State 19"""
    return 0

def t414002101_x42():
    """State 0,1"""
    if not GetEventFlag(2046429210):
        """State 2,10"""
        # talk:114025000:"Fie, another? Treading the heels of Miquella?"
        # talk:114025001:"Then, as that woman would surely say, we are in our purposes well aligned..."
        # talk:114025002:"But understand—your kind are not forgiven."
        # talk:114025003:"The Erdtree is my peoples' enemy—By Marika long betray'd, set aflame."
        # talk:114025004:"I believe Miquella's apologies, when he says our delivery will come..."
        # talk:114025005:"But never will I see your kind as worthy."
        assert t414002101_x31(text1=114025000, flag1=2048459208, mode3=1)
        """State 5"""
        SetEventFlag(2046429210, FlagState.On)
    elif GetEventFlag(2048459208) and not GetEventFlag(2048459205):
        """State 3,11"""
        # talk:114026000:"And yet, my oath I cannot overlook."
        # talk:114026001:"If Miquella it is whom you would seek, then comrade, allow me to give you this."
        # talk:114026002:"It'll show you where crosses can be found."
        assert t414002101_x31(text1=114026000, flag1=2048459209, mode3=1)
        """State 9"""
        SetEventFlag(2048459205, FlagState.On)
        """State 12"""
        assert t414002101_x44()
    elif not GetEventFlag(2048459205):
        """State 4,13"""
        # talk:114022000:"You have a knack for timing, my fellow."
        # talk:114022001:"I've found the site of a new cross. Take this."
        assert t414002101_x31(text1=114022000, flag1=2048459205, mode3=1)
        """State 16"""
        assert t414002101_x44()
    elif not GetEventFlag(2048459206):
        """State 6,14"""
        # talk:114023000:"Miquella has said as much himself—he wishes now to throw it all away."
        # talk:114023001:"He says the act—though undoubtedly painful—will sear clean the Erdtree's wanton sin."
        # talk:114023002:"The truth of his claim can be found at each cross."
        # talk:114023003:"Tis evidence enough to earn my belief."
        assert t414002101_x31(text1=114023000, flag1=2048459206, mode3=1)
    elif GetEventFlag(2048452700):
        """State 8,17"""
        assert t414002101_x47(flag4=2048459227, flag5=2048459229, flag6=2048452700, flag7=2048452701)
    else:
        """State 7,15"""
        # talk:114024000:"Go to the misshapen tree of umbra."
        # talk:114024001:"In that forsaken place, blood must spill—the blood of your fellows, the Erdtree faithful."
        assert t414002101_x31(text1=114024000, flag1=2048459207, mode3=1)
        """State 18"""
        assert t414002101_x48(flag1=2048459226, flag2=2048459228, flag3=2048452700)
    """State 19"""
    return 0

def t414002101_x43():
    """State 0,1"""
    if not GetEventFlag(2046429210):
        """State 2,13"""
        # talk:114035000:"Fie, another? Treading the heels of Miquella?"
        # talk:114035001:"A brazen fellow you must surely be, to loose your tongue to a stranger as I."
        # talk:114035002:"Do you presume us allies, even now? Though Miquella's spell is newly broken?"
        # talk:114035003:"I must profess, the spell mattered little."
        # talk:114035004:"Uphold his covenant Miquella shall, and in godhood redeem our rueful clan."
        # talk:114035005:"Then Marika, and vilest Erdtree both, will at last be from divinity wrench'd."
        # talk:114035006:"And surely I...contented I will be."
        assert t414002101_x31(text1=114035000, flag1=2048459210, mode3=1)
        """State 6"""
        SetEventFlag(2046429210, FlagState.On)
        """State 8"""
        SetEventFlag(2048459220, FlagState.On)
    elif not GetEventFlag(2048459210):
        """State 3,10"""
        # talk:114030000:"Intriguing. What remains there to be said?"
        # talk:114030001:"Do you presume us allies, even now? Though Miquella's spell is newly broken?"
        # talk:114030002:"I must profess, the spell mattered little."
        # talk:114030003:"Uphold his covenant Miquella shall, and in godhood redeem our rueful clan."
        # talk:114030004:"Then Marika, and vilest Erdtree both, will at last be from divinity wrench'd."
        # talk:114030005:"And surely I...contented I will be."
        assert t414002101_x31(text1=114030000, flag1=2048459210, mode3=1)
        """State 7"""
        SetEventFlag(2048459220, FlagState.On)
    elif not GetEventFlag(2048459211):
        """State 4,11"""
        # talk:114040000:"But first, clear resounds the call of vengeance."
        # talk:114040001:"The impaler, Messmer, must pay his due."
        # talk:114040002:"In vengeance for the flames, my blade I wield..."
        # talk:114040003:"How could I allow myself to forget?"
        # talk:114040004:"Revenge alone assures me peace of mind."
        assert t414002101_x31(text1=114040000, flag1=2048459211, mode3=1)
    else:
        """State 5,12"""
        # talk:114050000:"Think not to hinder me upon my path."
        # talk:114050001:"Lest you too wish to face the reckoning."
        assert t414002101_x31(text1=114050000, flag1=2048459212, mode3=1)
        """State 9"""
        SetEventFlag(2048459219, FlagState.On)
    """State 14"""
    return 0

def t414002101_x44():
    """State 0,1"""
    if not GetEventFlag(2046429211):
        """State 3,4"""
        SetEventFlag(2046429211, FlagState.On)
    else:
        """State 2"""
        pass
    """State 5"""
    SetEventFlag(2048459221, FlagState.On)
    """State 8"""
    SetEventFlag(2048452701, FlagState.On)
    """State 6"""
    SetEventFlag(2048452707, FlagState.On)
    """State 7"""
    SetUpdateDistance(30)
    """State 9"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 10"""
    SetEventFlag(2048452701, FlagState.Off)
    """State 11"""
    # lot:106120:Cross Map
    assert t414002101_x3(lot1=106120) and (not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1)
    """State 12"""
    return 0

def t414002101_x45(flag8=_, flag9=_, action1=_):
    """State 0,1"""
    SetEventFlag(flag8, FlagState.On)
    """State 2"""
    SetEventFlag(flag9, FlagState.Off)
    """State 3"""
    SetUpdateDistance(17)
    """State 4"""
    assert t414002101_x4(action1=action1)
    """State 5"""
    return 0

def t414002101_x46():
    """State 0"""
    while Loop('mainloop'):
        """State 2"""
        if GetEventFlag(4365):
            """State 4"""
            while True:
                """State 10"""
                # actionbutton:6000:"Talk"
                call = t414002101_x0(actionbutton1=6000, flag14=6001, flag18=6000, flag19=6000, flag20=6000, flag21=6000,
                                     flag13=2046422702)
                if call.Done():
                    break
                elif (GetEventFlag(2046422707) and not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames()
                      > 1 and not GetEventFlag(2046429209)):
                    """State 1,11"""
                    # action:24141000:"Map of cross sites received.\nCheck in inventory."
                    assert t414002101_x45(flag8=2046429209, flag9=2046422707, action1=24141000)
                elif GetEventFlag(4366):
                    """State 7"""
                    Continue('mainloop')
        elif GetEventFlag(4366):
            """State 5"""
            while True:
                """State 12"""
                # actionbutton:6000:"Talk"
                call = t414002101_x0(actionbutton1=6000, flag14=6001, flag18=6000, flag19=6000, flag20=6000, flag21=6000,
                                     flag13=2048452702)
                if call.Done():
                    break
                elif (GetEventFlag(2048452707) and not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames()
                      > 1 and not GetEventFlag(2048459215)):
                    """State 3,13"""
                    # action:24141001:"Map of cross sites received.\nCheck in inventory."
                    assert t414002101_x45(flag8=2048459215, flag9=2048452707, action1=24141001)
        elif GetEventFlag(4368):
            break
        else:
            """State 9,15"""
            # actionbutton:6000:"Talk"
            call = t414002101_x0(actionbutton1=6000, flag14=6001, flag18=6000, flag19=6000, flag20=6000, flag21=6000,
                                 flag13=6000)
            if call.Done():
                pass
            elif GetEventFlag(4365) or GetEventFlag(4366) or GetEventFlag(4368):
                """State 6"""
                continue
        """State 16"""
        Label('L0')
        return 0
    """State 8,14"""
    # actionbutton:6000:"Talk"
    assert (t414002101_x0(actionbutton1=6000, flag14=6001, flag18=6000, flag19=6000, flag20=6000, flag21=6000,
            flag13=2048452702))
    Goto('L0')

def t414002101_x47(flag4=_, flag5=_, flag6=_, flag7=_):
    """State 0,4"""
    # talk:114028000:"Look. Take this for your troubles, won't you?"
    # talk:114028001:"I desire not to be in your debt."
    assert t414002101_x31(text1=114028000, flag1=flag4, mode3=1)
    """State 1"""
    SetEventFlag(flag6, FlagState.Off)
    """State 3"""
    SetEventFlag(flag7, FlagState.On)
    """State 2"""
    SetEventFlag(flag5, FlagState.On)
    """State 5"""
    # lot:106110:Furnace Visage
    assert t414002101_x3(lot1=106110)
    """State 6"""
    return 0

def t414002101_x48(flag1=_, flag2=_, flag3=_):
    """State 0,1"""
    if not GetEventFlag(2046429219) and not GetEventFlag(2048459228):
        """State 4,15"""
        # goods:2001200:Scorpion Stew
        if ComparePlayerInventoryNumber(ItemType.Goods, 2001200, CompareType.GreaterOrEqual, 1, False):
            """State 2"""
            pass
        # goods:2001202:Scorpion Stew
        elif ComparePlayerInventoryNumber(ItemType.Goods, 2001202, CompareType.GreaterOrEqual, 1, False):
            """State 5"""
            pass
        else:
            """State 6,3"""
            Label('L0')
            Goto('L1')
        """State 7,25"""
        # action:24140000:"Give scorpion stew"
        # action:24140001:"Leave"
        call = t414002101_x35(action2=24140000, action3=24140001)
        if call.Get() == 0:
            """State 8,10"""
            if not GetEventFlag(2046429217) and not GetEventFlag(2048459226):
                """State 11,26"""
                # talk:114027000:"What's this?"
                # talk:114027001:"Do you think me in need of alms?"
                # talk:114027002:"Ah, but this dish..."
                # talk:114027003:"Tis fare o'the tower. I remember fondly this kin-clad scent."
                # talk:114027004:"...Brings back memories I'd all but forgot."
                # talk:114027005:"This, by my troth, is but a dismal copy."
                # talk:114027006:"Indeed, I think it rather plain to see..."
                # talk:114027007:"Things once broken can never be the same..."
                assert t414002101_x31(text1=114027000, flag1=flag1, mode3=1)
                """State 13"""
                SetEventFlag(flag3, FlagState.On)
                """State 21"""
                if GetEventFlag(4365):
                    """State 23,22"""
                    SetEventFlag(2046429221, FlagState.On)
                else:
                    """State 24"""
                    pass
                """State 20"""
                # eventflag:400612:lot:106110:Furnace Visage
                SetEventFlag(400612, FlagState.Off)
                """State 14"""
                # goods:2001200:Scorpion Stew
                if ComparePlayerInventoryNumber(ItemType.Goods, 2001200, CompareType.GreaterOrEqual, 1, False):
                    """State 16,18"""
                    # goods:2001200:Scorpion Stew
                    PlayerEquipmentQuantityChange(ItemType.Goods, 2001200, -1)
                else:
                    """State 17,19"""
                    # goods:2001202:Scorpion Stew
                    PlayerEquipmentQuantityChange(ItemType.Goods, 2001202, -1)
            else:
                """State 12,27"""
                # talk:114029000:"I've had my fill..."
                # talk:114029001:"Indeed, I have no wish...to wax nostalgic 'bout days gone by..."
                # talk:114029002:"Nor do I yearn to friendship kindle..."
                assert t414002101_x31(text1=114029000, flag1=flag2, mode3=1)
        elif call.Done():
            """State 9"""
            pass
    else:
        Goto('L0')
    """State 28"""
    Label('L1')
    return 0

