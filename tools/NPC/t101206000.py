# -*- coding: utf-8 -*-
def t101206000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t101206000_x5(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t101206000_1000():
    """State 0,2,3"""
    assert t101206000_x37()
    """State 1"""
    EndMachine(1000)
    Quit()

def t101206000_1101():
    """State 0,2,3"""
    assert t101206000_x35()
    """State 1"""
    EndMachine(1101)
    Quit()

def t101206000_2000():
    """State 0,2,3"""
    assert t101206000_x36()
    """State 1"""
    EndMachine(2000)
    Quit()

def t101206000_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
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

def t101206000_x1():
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

def t101206000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t101206000_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t101206000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t101206000_x1()
    else:
        """State 4,7"""
        call = t101206000_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t101206000_x1()
    """State 9"""
    return 0

def t101206000_x4():
    """State 0,1"""
    assert t101206000_x1()
    """State 2"""
    return 0

def t101206000_x5(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t101206000_x22(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t101206000_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t101206000_x6(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t101206000_x9(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t101206000_x13(val1=val1, z1=z1)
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
            call = t101206000_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t101206000_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t101206000_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t101206000_x7(val2=10, val3=12):
    """State 0,1"""
    call = t101206000_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t101206000_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t101206000_x8(flag1=6000, val2=10, val3=12):
    """State 0,8"""
    assert t101206000_x34()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t101206000_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t101206000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t101206000_x9(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t101206000_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t101206000_x0(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t101206000_x10(machine1=_, val6=_):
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

def t101206000_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t101206000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t101206000_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t101206000_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t101206000_x12():
    """State 0,1"""
    assert t101206000_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t101206000_x13(val1=5, z1=1):
    """State 0,2"""
    assert t101206000_x23()
    """State 1"""
    call = t101206000_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t101206000_x25()
    """State 4"""
    return 0

def t101206000_x14():
    """State 0,1"""
    assert t101206000_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t101206000_x15(val5=12):
    """State 0,1"""
    call = t101206000_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t101206000_x26()
    """State 3"""
    return 0

def t101206000_x16():
    """State 0,1"""
    assert t101206000_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t101206000_x17(val2=10, val3=12):
    """State 0,5"""
    assert t101206000_x34()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t101206000_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t101206000_x28()
    """Unused"""
    """State 6"""
    return 0

def t101206000_x18():
    """State 0,2"""
    call = t101206000_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t101206000_x19():
    """State 0,1"""
    assert t101206000_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t101206000_x20():
    """State 0,1"""
    assert t101206000_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t101206000_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t101206000_x22(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t101206000_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t101206000_x8(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t101206000_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t101206000_x33() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t101206000_x23():
    """State 0,1"""
    assert t101206000_x24()
    """State 2"""
    return 0

def t101206000_x24():
    """State 0,1"""
    assert t101206000_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t101206000_x25():
    """State 0,1"""
    call = t101206000_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t101206000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t101206000_x26():
    """State 0,1"""
    call = t101206000_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t101206000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t101206000_x27():
    """State 0,1"""
    call = t101206000_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t101206000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t101206000_x28():
    """State 0,1"""
    call = t101206000_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t101206000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t101206000_x29(text2=_, mode4=1):
    """State 0,4"""
    assert t101206000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t101206000_x30(text1=_, mode3=1):
    """State 0,4"""
    assert t101206000_x31() and CheckSpecificPersonTalkHasEnded(0)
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

def t101206000_x31():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t101206000_x32():
    """State 0,1"""
    assert t101206000_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t101206000_x33():
    """State 0,1"""
    assert t101206000_x1()
    """State 2"""
    return 0

def t101206000_x34():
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

def t101206000_x35():
    """State 0,1"""
    ShuffleRNGSeed(3)
    """State 2"""
    SetRNGSeed()
    if CompareRNGValue(CompareType.Equal, 0) == True:
        """State 3,6"""
        # talk:10180000:"Ha, ha, ha!"
        assert t101206000_x30(text1=10180000, mode3=1)
    elif CompareRNGValue(CompareType.Equal, 1) == True:
        """State 4,7"""
        # talk:10180100:"A curse! A curse upon you!"
        # talk:10180101:"Your path leads only to death!"
        assert t101206000_x30(text1=10180100, mode3=1)
    else:
        """State 5,8"""
        # talk:10180200:"You godless brute."
        # talk:10180201:"You'll soil your hands soon enough."
        # talk:10180202:"With mortal sin!"
        assert t101206000_x30(text1=10180200, mode3=1)
    """State 9"""
    return 0

def t101206000_x36():
    """State 0"""
    while True:
        """State 4"""
        # actionbutton:6000:"Talk"
        call = t101206000_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                             flag4=6000)
        if call.Done():
            break
        elif DoesSelfHaveSpEffect(9600):
            """State 1,2"""
            assert not DoesSelfHaveSpEffect(9600)
            """State 3"""
    """State 5"""
    return 0

def t101206000_x37():
    """State 0,9"""
    SetEventFlag(1036489300, FlagState.On)
    # talk:10100100:"You, please, I can read them."
    # talk:10100101:"Your fingers, please, your fingers..."
    assert t101206000_x29(text2=10100100, mode4=1)
    """State 1"""
    ClearPreviousMenuSelection()
    ClearTalkListData()
    """State 2"""
    # action:21011003:"Show hands"
    AddTalkListData(1, 21011003, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5"""
        # eventflag:1046367500:lot:1046360500:Dectus Medallion (Left)
        # eventflag:1051397900:lot:1051390900:Dectus Medallion (Right)
        if GetEventFlag(1046367500) and GetEventFlag(1051397900):
            """State 7,10"""
            # talk:10108100:"Oh, bless you..."
            # talk:10108101:"Bless you..."
            # talk:10108102:"..."
            # talk:10108103:"You. The one who holds both half crescents."
            # talk:10108104:"Take the path to the Grand Lift ahead."
            # talk:10108105:"For you...are the one who will be Lord."
            # talk:10108106:"..."
            # talk:10108107:"Bear witness, one and all! The Lord is returned!"
            # talk:10108108:"The Elden Lord is come again!"
            assert t101206000_x29(text2=10108100, mode4=1)
        else:
            """State 8,11"""
            # talk:10108000:"What a pity it is, to be without the right."
            # talk:10108001:"All you can do is stand, at a loss."
            # talk:10108002:"Without even the half crescents that wish to be whole."
            # talk:10108003:"Before the unmoving, unfeeling Grand Lift ahead."
            # talk:10108004:"..."
            # talk:10108005:"Or, are you planning to throw yourself to the waters?"
            # talk:10108006:"To find the coward's passage, through the dim cavern?"
            assert t101206000_x29(text2=10108000, mode4=1)
    else:
        """State 6"""
        pass
    """State 12"""
    return 0

