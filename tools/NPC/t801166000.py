# -*- coding: utf-8 -*-
def t801166000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t801166000_x5(flag7=4748, flag8=4746, flag9=4747, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag10=6000, flag11=6001, flag12=6000, flag13=6000, flag14=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1)
    Quit()

def t801166000_1000():
    """State 0,2,3"""
    assert t801166000_x37(flag1=1041329200, shop1=100650, shop2=100674, flag2=1041322700)
    """State 1"""
    EndMachine(1000)
    Quit()

def t801166000_1001():
    """State 0,2,3"""
    assert t801166000_x38()
    """State 1"""
    EndMachine(1001)
    Quit()

def t801166000_1101():
    """State 0,2,3"""
    assert t801166000_x39(flag6=1041322705)
    """State 1"""
    EndMachine(1101)
    Quit()

def t801166000_1102():
    """State 0,2,3"""
    t801166000_x40(flag5=1041329205)
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t801166000_1103():
    """State 0,2,3"""
    assert t801166000_x41()
    """State 1"""
    EndMachine(1103)
    Quit()

def t801166000_2000():
    """State 0,2,3"""
    assert t801166000_x42(flag3=1041322706, flag4=1041322707)
    """State 1"""
    EndMachine(2000)
    Quit()

def t801166000_x0(actionbutton1=6000, flag11=6001, flag15=6000, flag16=6000, flag17=6000, flag18=6000, flag10=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag11) or GetEventFlag(flag15) or GetEventFlag(flag16) or GetEventFlag(flag17) or
                GetEventFlag(flag18))
        """State 4"""
        assert not GetEventFlag(flag10)
        """State 2"""
        if (GetEventFlag(flag10) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag11) and not GetEventFlag(flag15) and not GetEventFlag(flag16)
            and not GetEventFlag(flag17) and not GetEventFlag(flag18))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t801166000_x1():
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

def t801166000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t801166000_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t801166000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t801166000_x1()
    else:
        """State 4,7"""
        call = t801166000_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t801166000_x1()
    """State 9"""
    return 0

def t801166000_x4():
    """State 0,1"""
    assert t801166000_x1()
    """State 2"""
    return 0

def t801166000_x5(flag7=4748, flag8=4746, flag9=4747, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag10=6000, flag11=6001, flag12=6000, flag13=6000, flag14=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t801166000_x22(flag7=flag7, flag8=flag8, flag9=flag9, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag10=flag10, flag11=flag11, flag12=flag12,
                              flag13=flag13, flag14=flag14, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t801166000_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t801166000_x6(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag10=6000, flag11=6001, flag12=6000,
                  flag13=6000, flag14=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t801166000_x9(actionbutton1=actionbutton1, flag10=flag10, flag11=flag11, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t801166000_x13(val1=val1, z1=z1)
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
        elif GetEventFlag(flag14):
            Goto('L0')
        elif GetEventFlag(flag12) and not GetEventFlag(flag13) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t801166000_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t801166000_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t801166000_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t801166000_x7(val2=10, val3=12):
    """State 0,1"""
    call = t801166000_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t801166000_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t801166000_x8(flag7=4748, val2=10, val3=12):
    """State 0,8"""
    assert t801166000_x36()
    """State 1"""
    if GetEventFlag(flag7):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t801166000_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t801166000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t801166000_x9(actionbutton1=6000, flag10=6000, flag11=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t801166000_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t801166000_x0(actionbutton1=actionbutton1, flag11=flag11, flag15=6000, flag16=6000, flag17=6000,
                flag18=6000, flag10=flag10))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801166000_x10(machine1=_, val6=_):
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

def t801166000_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t801166000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t801166000_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t801166000_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t801166000_x12():
    """State 0,1"""
    assert t801166000_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t801166000_x13(val1=5, z1=1):
    """State 0,2"""
    assert t801166000_x23()
    """State 1"""
    call = t801166000_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t801166000_x25()
    """State 4"""
    return 0

def t801166000_x14():
    """State 0,1"""
    assert t801166000_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t801166000_x15(val5=12):
    """State 0,1"""
    call = t801166000_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t801166000_x26()
    """State 3"""
    return 0

def t801166000_x16():
    """State 0,1"""
    assert t801166000_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t801166000_x17(val2=10, val3=12):
    """State 0,5"""
    assert t801166000_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t801166000_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t801166000_x28()
    """Unused"""
    """State 6"""
    return 0

def t801166000_x18():
    """State 0,2"""
    call = t801166000_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t801166000_x19():
    """State 0,1"""
    assert t801166000_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t801166000_x20():
    """State 0,1"""
    assert t801166000_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t801166000_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t801166000_x22(flag7=4748, flag8=4746, flag9=4747, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag10=6000, flag11=6001, flag12=6000, flag13=6000, flag14=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t801166000_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag10=flag10, flag11=flag11, flag12=flag12, flag13=flag13, flag14=flag14, z1=z1,
                             z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag7):
            """State 3"""
            Label('L0')
            call = t801166000_x8(flag7=flag7, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag7):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag8) or GetEventFlag(flag9):
            """State 2"""
            call = t801166000_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag7):
                Goto('L0')
            elif not GetEventFlag(flag8) and not GetEventFlag(flag9):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t801166000_x35() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t801166000_x23():
    """State 0,1"""
    assert t801166000_x24()
    """State 2"""
    return 0

def t801166000_x24():
    """State 0,1"""
    assert t801166000_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t801166000_x25():
    """State 0,1"""
    call = t801166000_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t801166000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801166000_x26():
    """State 0,1"""
    call = t801166000_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t801166000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801166000_x27():
    """State 0,1"""
    call = t801166000_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t801166000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801166000_x28():
    """State 0,1"""
    call = t801166000_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t801166000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801166000_x29(text4=_, mode6=1):
    """State 0,4"""
    assert t801166000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode6 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t801166000_x30(text3=_, mode5=1):
    """State 0,4"""
    assert t801166000_x31() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 1)
    """State 3"""
    if mode5 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t801166000_x31():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t801166000_x32():
    """State 0,1"""
    assert t801166000_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t801166000_x33(text2=80130000, flag1=1041329200, mode4=1):
    """State 0,5"""
    assert t801166000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
    """State 1"""
    # talk:80130000:"Well…"
    # talk:80130001:"It's been an age since I've seen a customer."
    # talk:80130002:"How can I help, here at the end of the earth?"
    TalkToPlayer(text2, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t801166000_x34(text1=_, flag4=_, mode3=1):
    """State 0,5"""
    assert t801166000_x31() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag4, FlagState.On)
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

def t801166000_x35():
    """State 0,1"""
    assert t801166000_x1()
    """State 2"""
    return 0

def t801166000_x36():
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

def t801166000_x37(flag1=1041329200, shop1=100650, shop2=100674, flag2=1041322700):
    """State 0,1"""
    assert t801166000_x43(flag1=flag1, flag2=flag2)
    """State 2"""
    assert t801166000_x44(shop1=shop1, shop2=shop2)
    """State 3"""
    return 0

def t801166000_x38():
    """State 0,1"""
    # talk:80186300:"You've never heard?"
    # talk:80186301:"Of the swiftness of a wanderer's fury."
    assert t801166000_x30(text3=80186300, mode5=1)
    """State 2"""
    return 0

def t801166000_x39(flag6=1041322705):
    """State 0,3"""
    if not GetEventFlag(flag6):
        """State 1,4"""
        # talk:80186000:"Agh!"
        assert t801166000_x34(text1=80186000, flag4=flag6, mode3=1)
    else:
        """State 2,5"""
        # talk:80186100:"Enough of that."
        # talk:80186101:"Surely you are no highwayman."
        assert t801166000_x34(text1=80186100, flag4=flag6, mode3=1)
    """State 6"""
    return 0

def t801166000_x40(flag5=1041329205):
    """State 0,2"""
    if not GetEventFlag(flag5):
        """State 3,5"""
        # talk:80186200:"A pity, this."
        # talk:80186201:"Our descent into savagery."
        assert t801166000_x34(text1=80186200, flag4=flag5, mode3=1)
    else:
        """State 4"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 6"""
    return 0

def t801166000_x41():
    """State 0,1"""
    # talk:80186400:"Offed by a highwayman?"
    # talk:80186401:"I must've lost my touch…"
    assert t801166000_x30(text3=80186400, mode5=1)
    """State 2"""
    return 0

def t801166000_x42(flag3=1041322706, flag4=1041322707):
    """State 0"""
    while True:
        """State 1"""
        # actionbutton:6000:"Talk"
        call = t801166000_x0(actionbutton1=6000, flag11=6001, flag15=6000, flag16=6000, flag17=6000, flag18=6000,
                             flag10=6000)
        if call.Done():
            break
        elif GetEventFlag(flag3) and not GetEventFlag(flag4):
            """State 2"""
            # talk:80186100:"Enough of that."
            # talk:80186101:"Surely you are no highwayman."
            assert t801166000_x34(text1=80186100, flag4=flag4, mode3=1)
    """State 3"""
    return 0

def t801166000_x43(flag1=1041329200, flag2=1041322700):
    """State 0,6"""
    if not GetEventFlag(flag2):
        """State 1"""
        if not GetEventFlag(flag1):
            """State 3,9"""
            # talk:80130000:"Well…"
            # talk:80130001:"It's been an age since I've seen a customer."
            # talk:80130002:"How can I help, here at the end of the earth?"
            assert t801166000_x33(text2=80130000, flag1=flag1, mode4=1)
        else:
            """State 4,7"""
            # talk:80130200:"Back already?"
            # talk:80130201:"Unusual fellow, aren't we."
            # talk:80130202:"Did this aged merchant have something that caught your eye?"
            assert t801166000_x29(text4=80130200, mode6=1)
    else:
        """State 5,8"""
        # talk:80130100:"Anything else for you?"
        assert t801166000_x29(text4=80130100, mode6=1)
    """State 2"""
    SetEventFlag(flag2, FlagState.On)
    """State 10"""
    return 0

def t801166000_x44(shop1=100650, shop2=100674):
    """State 0"""
    while True:
        """State 1"""
        ClearPreviousMenuSelection()
        ClearTalkActionState()
        ClearTalkListData()
        """State 2"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000011:"Sell"
        AddTalkListData(2, 20000011, -1)
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 3"""
        ShowShopMessage(TalkOptionsType.Regular)
        """State 4"""
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6"""
            OpenRegularShop(shop1, shop2)
            """State 7"""
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 9"""
            OpenSellShop(-1, -1)
            """State 8"""
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        else:
            """State 10,11"""
            # talk:80130300:"Have a safe journey."
            assert t801166000_x29(text4=80130300, mode6=1)
            """State 12"""
            return 0

