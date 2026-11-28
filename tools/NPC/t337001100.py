# -*- coding: utf-8 -*-
def t337001100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t337001100_x15(flag1=3863, flag2=3861, flag3=3862, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    Quit()

def t337001100_1000():
    """State 0,2,3"""
    assert t337001100_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t337001100_2000():
    """State 0,2,3"""
    assert t337001100_x1()
    """State 1"""
    EndMachine(2000)
    Quit()

def t337001100_x0():
    """State 0,1"""
    if GetEventFlag(3865):
        """State 3"""
        assert t337001100_x2()
    elif GetEventFlag(3866):
        """State 4"""
        assert t337001100_x3()
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t337001100_x1():
    """State 0"""
    if GetEventFlag(3866):
        """State 1,4"""
        assert t337001100_x4()
    else:
        """State 2,3"""
        # actionbutton:6000:"Talk"
        assert (t337001100_x9(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=6000))
    """State 5"""
    return 0

def t337001100_x2():
    """State 0,1"""
    if not GetEventFlag(11009208):
        """State 2"""
        assert t337001100_x5()
    elif not GetEventFlag(11009204):
        """State 3"""
        assert t337001100_x6()
    else:
        """State 4"""
        assert t337001100_x7()
    """State 5"""
    return 0

def t337001100_x3():
    """State 0,3"""
    # talk:33704000:"Kill our lord..."
    # talk:33704001:"He is a stain upon all things golden..."
    # talk:33704002:"Kill Morgott, kingly impostor!"
    # talk:33704003:" "
    def WhilePaused():
        RequestAnimation(90305, -1)
    assert t337001100_x39(text1=33704000, mode3=1)
    """State 1"""
    SetEventFlag(11009235, FlagState.On)
    """State 2"""
    Quit()
    """Unused"""
    """State 4"""
    return 0

def t337001100_x4():
    """State 0,3"""
    # actionbutton:6000:"Talk"
    call = t337001100_x9(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000)
    if call.Done():
        """State 4"""
        return 0
    elif GetEventFlag(11009235):
        """State 1,2"""
        Quit()

def t337001100_x5():
    """State 0,1"""
    if not GetEventFlag(11009205):
        """State 2,9"""
        # talk:33700100:"Welcome, dear guest."
        # talk:33700101:"After being out there, it must be quite surprising,"
        # talk:33700102:"to see our capital, cradled by the Erdtree, showered by an eternal wellspring of grace."
        # talk:33700103:"The sights, the sounds, the luscious scents. Each precisely as they should be. Each eternal."
        assert t337001100_x39(text1=33700100, mode3=1)
        """State 6"""
        SetEventFlag(11009205, FlagState.On)
    elif not GetEventFlag(11009206):
        """State 3,10"""
        # talk:33700200:"Oh?"
        # talk:33700201:"I didn't notice that you were Tarnished."
        # talk:33700202:"..."
        # talk:33700203:"Now, you mustn't take this the wrong way."
        # talk:33700204:"But you must leave the capital at once."
        assert t337001100_x39(text1=33700200, mode3=1)
        """State 7"""
        SetEventFlag(11009206, FlagState.On)
    elif not GetEventFlag(11009207):
        """State 4,11"""
        # talk:33700300:"It is for your own good, I assure you."
        # talk:33700301:"All things have their proper place."
        # talk:33700302:"We, having been chosen by grace, were given this Golden Capital."
        # talk:33700303:"You, on the other hand, have your own home, which is a far cry from here."
        # talk:33700304:"So far, in fact, that it cannot be further marred by your touch."
        # talk:33700305:"The Shattering caused a great many fools to overstep their bounds."
        # talk:33700306:"Their impudence led to insurgency against Morgott, Lord of Grace. They raised an army, and sought to lay siege to this sacred ground."
        # talk:33700307:"But do you see where it got them? King Morgott's rule would not be shaken!"
        # talk:33700308:"Their attempt to defile the capital failed, and while we revelled in eternal grace,"
        # talk:33700309:"the traitors were eyed by the grotesque Fell Omen, and their corpses piled high outside the wall!"
        # talk:33700310:"The lesson here is self-evident."
        # talk:33700311:"The capital is simply not where you belong."
        assert t337001100_x39(text1=33700300, mode3=1)
        """State 8"""
        SetEventFlag(11009207, FlagState.On)
    else:
        """State 5,12"""
        # talk:33700400:"You mustn't take it the wrong way."
        # talk:33700401:"But you must leave the capital at once."
        assert t337001100_x39(text1=33700400, mode3=1)
        """State 13"""
        assert t337001100_x8()
    """State 14"""
    return 0

def t337001100_x6():
    """State 0,1"""
    if GetEventFlag(11009218) and GetEventFlag(11009217):
        """State 2,5"""
        # talk:33702100:"Haven't set off to hunt the Omen yet?"
        # talk:33702101:"That wretched screeching... I feel as if I could go mad."
        assert t337001100_x39(text1=33702100, mode3=1)
    elif GetEventFlag(11009218):
        """State 3,6"""
        # talk:33702000:"Haven't set off to hunt the Omen yet?"
        # talk:33702001:"Well, you're certainly dragging your heels more than I foresaw."
        # talk:33702002:"I forgive you."
        # talk:33702003:"We Shanehaights are known for patience, a virtue amongst the noble."
        assert t337001100_x39(text1=33702000, mode3=1)
    else:
        """State 4,7"""
        # talk:33701100:"Get on with it, then."
        # talk:33701101:"Hunt down the vile Omen scurrying about in the Undercapital, and give us peace from those wretched howls."
        # talk:33701102:"I know you can do it. Do not dishonour House Shanehaight."
        assert t337001100_x39(text1=33701100, mode3=1)
    """State 8"""
    return 0

def t337001100_x7():
    """State 0,1"""
    if not GetEventFlag(11009209):
        """State 2,7"""
        # talk:33703000:"Ohh, there you are, pleased to see you."
        # talk:33703001:"You must've expunged the Omen from the repository."
        # talk:33703002:"Otherwise their revolting screeches would still be affronting my ears."
        # talk:33703003:"Well, you've done us a fine service, I must say."
        # talk:33703004:"The Erdbishops will be very pleased to hear it."
        # talk:33703005:"No, this is above their station..."
        # talk:33703006:"If I explained that this was all my idea,"
        # talk:33703007:"I could be granted audience with Morgott, Lord of Grace."
        # talk:33703008:"What a wondrous opportunity."
        # talk:33703009:"That a viscount as myself might be seen by the Lord of Grace."
        # talk:33703010:"Such an honour will place me amongst the most venerated Shanehaights."
        assert t337001100_x39(text1=33703000, mode3=1)
        """State 5"""
        SetEventFlag(11009209, FlagState.On)
    elif not GetEventFlag(11009210):
        """State 3,8"""
        # talk:33703100:"Oh, very sorry, I almost forgot about you completely."
        # talk:33703101:"This Shanehaight heirloom has been held for generations."
        # talk:33703102:"It is yours now, a reward for your fearless execution of my request."
        assert t337001100_x39(text1=33703100, mode3=1)
        """State 6"""
        SetEventFlag(11009210, FlagState.On)
        """State 10"""
        # lot:102600:Glowstone
        assert t337001100_x12(lot1=102600)
        """State 11"""
        # talk:33703200:"I'm afraid its worth might be lost on a Tarnished, but..."
        # talk:33703201:"For everything, there is a first. For you, and for House Shanehaight, and its newfound glory."
        assert t337001100_x39(text1=33703200, mode3=1)
    else:
        """State 4,9"""
        # talk:33703300:"Now, I need to get myself ready."
        # talk:33703301:"If fortune favours me, and I am seen by the Lord of Grace,"
        # talk:33703302:"I'd be put to shame if I didn't look my very best."
        assert t337001100_x39(text1=33703300, mode3=1)
    """State 12"""
    return 0

def t337001100_x8():
    """State 0,1"""
    # goods:1200:Gold-Pickled Fowl Foot
    if ComparePlayerInventoryNumber(ItemType.Goods, 1200, CompareType.GreaterOrEqual, 1, False):
        """State 2,4"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 5"""
        AddTalkListData(1, 23371000, -1)
        AddTalkListData(2, 23371001, -1)
        """State 6"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 7"""
        if GetTalkListEntryResult() == 1:
            """State 8,10"""
            if not GetEventFlag(11009204):
                """State 11,15"""
                # talk:33701000:"Well, what have we here..."
                # talk:33701001:"You hunt Omen, do you?"
                # talk:33701002:"Mm-hmm, yes it appears so..."
                # talk:33701003:"Well, then perhaps we can talk."
                # talk:33701004:"For a barbarous Tarnished, you see the difference between right and wrong rather clearly."
                # talk:33701005:"Very well. I permit your stay in the capital for the time being."
                # talk:33701006:"And in the name of the house of Shanehaight, I beseech you hunt down the foul Omen."
                # talk:33701007:"The Undercapital is a repository of waste."
                # talk:33701008:"For ages it's teemed with repulsive Omen. Fiendlings, even, who've never lost a horn."
                # talk:33701009:"And what's worse, they've taken to bellowing in a most blood-curdling manner. You can hear it all the way up here."
                # talk:33701010:"A vile, ceaseless affront to the Erdtree's sanctity."
                assert t337001100_x39(text1=33701000, mode3=1)
            else:
                """State 12,16"""
                # talk:999999997:""
                assert t337001100_x39(text1=999999997, mode3=1)
                """State 13"""
                SetEventFlag(11009209, FlagState.On)
            """State 14"""
            SetEventFlag(11009208, FlagState.On)
        else:
            """State 9"""
            pass
    else:
        """State 3"""
        pass
    """State 17"""
    return 0

def t337001100_x9(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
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
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t337001100_x10():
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

def t337001100_x11():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t337001100_x12(lot1=102600):
    """State 0,1"""
    # lot:102600:Glowstone
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t337001100_x13(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t337001100_x29()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t337001100_x10()
    else:
        """State 4,7"""
        call = t337001100_x40()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t337001100_x10()
    """State 9"""
    return 0

def t337001100_x14():
    """State 0,1"""
    assert t337001100_x10()
    """State 2"""
    return 0

def t337001100_x15(flag1=3863, flag2=3861, flag3=3862, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t337001100_x32(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t337001100_x31()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t337001100_x16(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t337001100_x19(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t337001100_x23(val1=val1, z1=z1)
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
            call = t337001100_x25(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t337001100_x36() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t337001100_x21(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t337001100_x17(val2=10, val3=12):
    """State 0,1"""
    call = t337001100_x27(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t337001100_x13(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t337001100_x18(flag1=3863, val2=10, val3=12):
    """State 0,8"""
    assert t337001100_x42()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t337001100_x30()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t337001100_x10()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t337001100_x19(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t337001100_x20(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t337001100_x9(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t337001100_x20(machine1=_, val6=_):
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

def t337001100_x21(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t337001100_x10()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t337001100_x22()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t337001100_x37()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t337001100_x22():
    """State 0,1"""
    assert t337001100_x20(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t337001100_x23(val1=5, z1=1):
    """State 0,2"""
    assert t337001100_x33()
    """State 1"""
    call = t337001100_x24()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t337001100_x35()
    """State 4"""
    return 0

def t337001100_x24():
    """State 0,1"""
    assert t337001100_x20(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t337001100_x25(val5=12):
    """State 0,1"""
    call = t337001100_x26()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t337001100_x36()
    """State 3"""
    return 0

def t337001100_x26():
    """State 0,1"""
    assert t337001100_x20(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t337001100_x27(val2=10, val3=12):
    """State 0,5"""
    assert t337001100_x42()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t337001100_x28()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t337001100_x38()
    """Unused"""
    """State 6"""
    return 0

def t337001100_x28():
    """State 0,2"""
    call = t337001100_x20(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t337001100_x29():
    """State 0,1"""
    assert t337001100_x20(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t337001100_x30():
    """State 0,1"""
    assert t337001100_x20(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t337001100_x31():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t337001100_x32(flag1=3863, flag2=3861, flag3=3862, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t337001100_x16(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t337001100_x18(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t337001100_x17(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t337001100_x41() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t337001100_x33():
    """State 0,1"""
    assert t337001100_x34()
    """State 2"""
    return 0

def t337001100_x34():
    """State 0,1"""
    assert t337001100_x20(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t337001100_x35():
    """State 0,1"""
    call = t337001100_x20(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t337001100_x14()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t337001100_x36():
    """State 0,1"""
    call = t337001100_x20(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t337001100_x14()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t337001100_x37():
    """State 0,1"""
    call = t337001100_x20(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t337001100_x14()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t337001100_x38():
    """State 0,1"""
    call = t337001100_x20(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t337001100_x14()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t337001100_x39(text1=_, mode3=1):
    """State 0,4"""
    assert t337001100_x11() and CheckSpecificPersonTalkHasEnded(0)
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

def t337001100_x40():
    """State 0,1"""
    assert t337001100_x20(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t337001100_x41():
    """State 0,1"""
    assert t337001100_x10()
    """State 2"""
    return 0

def t337001100_x42():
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

