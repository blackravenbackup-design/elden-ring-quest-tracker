# -*- coding: utf-8 -*-
def t323003500_1():
    """State 0,2"""
    SetUpdateDistance(20)
    """State 3"""
    # actionbutton:6000:"Talk"
    call = t323003500_x5(flag1=4243, flag2=4241, flag3=4242, val1=5, val2=10, val3=12, val4=12, val5=20, actionbutton1=6000,
                         flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000,
                         z4=1000000, mode1=1, mode2=1)
    assert GetEventFlag(35009326)
    """State 1"""
    Quit()

def t323003500_1000():
    """State 0,2"""
    assert t323003500_x36()
    """State 1"""
    EndMachine(1000)
    Quit()

def t323003500_1101():
    """State 0,2,3"""
    assert t323003500_x37()
    """State 1"""
    EndMachine(1101)
    Quit()

def t323003500_1102():
    """State 0,2,3"""
    t323003500_x38()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t323003500_1103():
    """State 0,2,3"""
    assert t323003500_x39()
    """State 1"""
    EndMachine(1103)
    Quit()

def t323003500_2000():
    """State 0,2,3"""
    assert t323003500_x40()
    """State 1"""
    EndMachine(2000)
    Quit()

def t323003500_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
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

def t323003500_x1():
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

def t323003500_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t323003500_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t323003500_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t323003500_x1()
    else:
        """State 4,7"""
        call = t323003500_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t323003500_x1()
    """State 9"""
    return 0

def t323003500_x4():
    """State 0,1"""
    assert t323003500_x1()
    """State 2"""
    return 0

def t323003500_x5(flag1=4243, flag2=4241, flag3=4242, val1=5, val2=10, val3=12, val4=12, val5=20, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t323003500_x22(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t323003500_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t323003500_x6(val1=5, val2=10, val3=12, val4=12, val5=20, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t323003500_x9(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t323003500_x13(val1=val1, z1=z1)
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
            call = t323003500_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t323003500_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t323003500_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t323003500_x7(val2=10, val3=12):
    """State 0,1"""
    call = t323003500_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t323003500_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t323003500_x8(flag1=4243, val2=10, val3=12):
    """State 0,8"""
    assert t323003500_x35()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t323003500_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t323003500_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t323003500_x9(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t323003500_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t323003500_x0(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t323003500_x10(machine1=_, val6=_):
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

def t323003500_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t323003500_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t323003500_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t323003500_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t323003500_x12():
    """State 0,1"""
    assert t323003500_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t323003500_x13(val1=5, z1=1):
    """State 0,2"""
    assert t323003500_x23()
    """State 1"""
    call = t323003500_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t323003500_x25()
    """State 4"""
    return 0

def t323003500_x14():
    """State 0,1"""
    assert t323003500_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t323003500_x15(val5=20):
    """State 0,1"""
    call = t323003500_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t323003500_x26()
    """State 3"""
    return 0

def t323003500_x16():
    """State 0,1"""
    assert t323003500_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t323003500_x17(val2=10, val3=12):
    """State 0,5"""
    assert t323003500_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t323003500_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t323003500_x28()
    """Unused"""
    """State 6"""
    return 0

def t323003500_x18():
    """State 0,2"""
    call = t323003500_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t323003500_x19():
    """State 0,1"""
    assert t323003500_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t323003500_x20():
    """State 0,1"""
    assert t323003500_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t323003500_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t323003500_x22(flag1=4243, flag2=4241, flag3=4242, val1=5, val2=10, val3=12, val4=12, val5=20, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t323003500_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t323003500_x8(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t323003500_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t323003500_x34() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t323003500_x23():
    """State 0,1"""
    assert t323003500_x24()
    """State 2"""
    return 0

def t323003500_x24():
    """State 0,1"""
    assert t323003500_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t323003500_x25():
    """State 0,1"""
    call = t323003500_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t323003500_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t323003500_x26():
    """State 0,1"""
    call = t323003500_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t323003500_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t323003500_x27():
    """State 0,1"""
    call = t323003500_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t323003500_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t323003500_x28():
    """State 0,1"""
    call = t323003500_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t323003500_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t323003500_x29(text3=_, mode5=1):
    """State 0,4"""
    assert t323003500_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t323003500_x30(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t323003500_x32() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t323003500_x31(text1=_, mode3=1):
    """State 0,4"""
    assert t323003500_x32() and CheckSpecificPersonTalkHasEnded(0)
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

def t323003500_x32():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t323003500_x33():
    """State 0,1"""
    assert t323003500_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t323003500_x34():
    """State 0,1"""
    assert t323003500_x1()
    """State 2"""
    return 0

def t323003500_x35():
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

def t323003500_x36():
    """State 0,1"""
    if GetEventFlag(4246):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t323003500_x41()
    elif GetEventFlag(4249):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90310, -1)
        assert t323003500_x44()
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t323003500_x37():
    """State 0,1"""
    if not GetEventFlag(35002721):
        """State 5"""
        # talk:32380000:" "
        assert t323003500_x31(text1=32380000, mode3=1)
        """State 3"""
        SetEventFlag(35002721, -1)
    elif not GetEventFlag(35002722):
        """State 6"""
        # talk:32380000:" "
        assert t323003500_x31(text1=32380000, mode3=1)
        """State 4"""
        SetEventFlag(35002722, -1)
    else:
        """State 2"""
        pass
    """State 7"""
    return 0

def t323003500_x38():
    """State 0,2"""
    if not GetEventFlag(35009303):
        """State 3,6"""
        # talk:32380010:" "
        assert t323003500_x31(text1=32380010, mode3=1)
    else:
        """State 4"""
        pass
    """State 5"""
    SetEventFlag(35009303, FlagState.On)
    """State 1"""
    Quit()
    """Unused"""
    """State 7"""
    return 0

def t323003500_x39():
    """State 0,1"""
    # talk:32380020:" "
    assert t323003500_x31(text1=32380020, mode3=1)
    """State 2"""
    return 0

def t323003500_x40():
    """State 0,1"""
    if not GetEventFlag(4246):
        """State 2"""
        # actionbutton:6000:"Talk"
        assert (t323003500_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                flag4=6000))
    else:
        """State 3"""
        assert t323003500_x47()
    """State 4"""
    return 0

def t323003500_x41():
    """State 0,1"""
    if not GetEventFlag(35009306):
        """State 2"""
        assert t323003500_x42()
    else:
        """State 3"""
        assert t323003500_x43()
    """State 4"""
    return 0

def t323003500_x42():
    """State 0,1"""
    if not GetEventFlag(35009307):
        """State 10"""
        # talk:32302100:"Who are you?"
        assert t323003500_x29(text3=32302100, mode5=1)
    else:
        """State 11"""
        # talk:32302500:"Let me out. Let me out of here."
        assert t323003500_x29(text3=32302500, mode5=1)
    """State 2"""
    ClearPreviousMenuSelection()
    ClearTalkListData()
    """State 3"""
    # action:23231000:"Leave your gaol!"
    AddTalkListData(1, 23231000, -1)
    # action:23231001:"Say nothing"
    AddTalkListData(2, 23231001, -1)
    """State 4"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 5"""
    if GetTalkListEntryResult() == 1:
        """State 12"""
        # talk:32302200:"I've been here long enough."
        # talk:32302201:"I will kill again. And defile each corpse with care."
        # talk:32302202:"Just to be sure. That when they're reborn…"
        # talk:32302203:"They'll be cursed. Along with their children, and their children's children, for all time to come…"
        assert t323003500_x29(text3=32302200, mode5=1)
        """State 6"""
        SetEventFlag(35009306, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 13"""
        # talk:32302400:"I am the Dung Eater."
        # talk:32302401:"A scourge upon the living."
        # talk:32302402:"I must eat more. Defile more..."
        assert t323003500_x29(text3=32302400, mode5=1)
        """State 7"""
        SetEventFlag(35009307, FlagState.On)
    else:
        """State 8"""
        pass
    """State 9"""
    SetEventFlag(35002723, FlagState.On)
    """State 14"""
    return 0

def t323003500_x43():
    """State 0,2"""
    # talk:32302300:"I will kill again. And defile each corpse with care."
    # talk:32302301:"Just to be sure. That when they're reborn…"
    # talk:32302302:"They'll be cursed. Along with their children, and their children's children, for all time to come…"
    assert t323003500_x29(text3=32302300, mode5=1)
    """State 1"""
    SetEventFlag(35009308, FlagState.On)
    """State 3"""
    return 0

def t323003500_x44():
    """State 0,1"""
    assert t323003500_x45()
    """State 2"""
    return 0

def t323003500_x45():
    """State 0,1"""
    if not GetEventFlag(35009325):
        """State 16"""
        # talk:32305000:"Uur...urgh..."
        # talk:32305001:"A curse... A curse upon them all."
        # talk:32305002:"They'll be born cursed, all of them."
        # talk:32305003:"Along with their children, and their children's children, heh, for all time to come…"
        assert t323003500_x29(text3=32305000, mode5=1)
    else:
        """State 17"""
        # talk:32305100:"Uur...urgh..."
        # talk:32305101:"Curse you, Golden Order."
        # talk:32305102:"One day, you'll get what's coming."
        assert t323003500_x29(text3=32305100, mode5=1)
    """State 2"""
    ClearPreviousMenuSelection()
    ClearTalkListData()
    """State 3"""
    # goods:8193:Seedbed Curse
    # goods:8164:Seluvis's Potion
    if (ComparePlayerInventoryNumber(ItemType.Goods, 8193, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        8164, CompareType.GreaterOrEqual, 1, False)):
        """State 4"""
        # goods:8193:Seedbed Curse
        # action:23231003:"Use the Seedbed Curse"
        AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, 8193, CompareType.GreaterOrEqual, 1, False),
                          1, 23231003, -1)
        # goods:8164:Seluvis's Potion
        # action:23231002:"Administer Seluvis's Potion"
        AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, 8164, CompareType.GreaterOrEqual, 1, False) and not GetEventFlag(3569),
                          2, 23231002, -1)
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 8"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 9"""
        if GetTalkListEntryResult() == 1:
            """State 18"""
            assert t323003500_x46()
            """State 6"""
            if not GetEventFlag(35009334):
                """State 5"""
                SetEventFlag(35002725, FlagState.On)
                assert GetCurrentStateElapsedTime() > 0.7000000000000001
                """State 20"""
                # talk:32305600:"..."
                assert t323003500_x30(text2=32305600, flag9=35009338, mode4=1)
            else:
                """State 7"""
                SetEventFlag(35002726, 2)
                """State 15"""
                Quit()
        elif GetTalkListEntryResult() == 2:
            """State 19"""
            # talk:32305500:"Ah...argh..."
            # talk:32305501:"No... I am... the Dung Eater..."
            # talk:32305502:"I am..."
            # talk:32305503:"..."
            assert t323003500_x29(text3=32305500, mode5=1)
            """State 10"""
            # goods:8164:Seluvis's Potion
            PlayerEquipmentQuantityChange(ItemType.Goods, 8164, -1)
            """State 11"""
            SetEventFlag(35009326, FlagState.On)
        else:
            """State 12"""
            pass
        """State 14"""
        SetEventFlag(35009325, FlagState.On)
    else:
        """State 13"""
        SetEventFlag(35009325, FlagState.On)
    """State 21"""
    return 0

def t323003500_x46():
    """State 0"""
    while True:
        """State 1"""
        # goods:8193:Seedbed Curse
        if ComparePlayerInventoryNumber(ItemType.Goods, 8193, CompareType.GreaterOrEqual, 1, False):
            """State 2"""
            # goods:8193:Seedbed Curse
            PlayerEquipmentQuantityChange(ItemType.Goods, 8193, -1)
            """State 5"""
            if not GetEventFlag(35009327):
                """State 3"""
                SetEventFlag(35009327, FlagState.On)
            elif not GetEventFlag(35009328):
                """State 6"""
                SetEventFlag(35009328, FlagState.On)
            elif not GetEventFlag(35009329):
                """State 7"""
                SetEventFlag(35009329, FlagState.On)
            elif not GetEventFlag(35009330):
                """State 8"""
                SetEventFlag(35009330, FlagState.On)
            elif not GetEventFlag(35009334):
                """State 10"""
                SetEventFlag(35009334, FlagState.On)
            else:
                """State 9"""
                pass
        else:
            """State 4,11"""
            return 0

def t323003500_x47():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6000:"Talk"
        call = t323003500_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                             flag4=6000)
        if call.Done() or call.Done():
            break
        elif GetDistanceToPlayer() < 10 and not GetEventFlag(35002724) and not GetEventFlag(35009306):
            """State 3"""
            # talk:32302000:"..."
            # talk:32302001:"Let me out! Let me out of here!"
            # talk:32302002:"Must eat more! Defile more!"
            # talk:32302003:"Everything that matters to you!"
            # talk:32302004:"For generations to come!"
            # talk:32302005:"I am the Dung Eater!"
            # talk:32302006:"A scourge upon the living!"
            call = t323003500_x30(text2=32302000, flag9=35002724, mode4=1)
            if call.Done():
                pass
            elif GetEventFlag(35002723) or GetDistanceToPlayer() > 20:
                """State 1"""
                break
    """State 4"""
    return 0

