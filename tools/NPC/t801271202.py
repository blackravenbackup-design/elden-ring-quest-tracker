# -*- coding: utf-8 -*-
def t801271202_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t801271202_x5(flag9=4803, flag10=4801, flag11=4802, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1)
    Quit()

def t801271202_1000():
    """State 0,2,3"""
    assert (t801271202_x37(flag1=12029100, shop1=100925, shop2=100949, flag2=12029101, flag3=12029102, flag4=12029103,
            flag5=12022720))
    """State 1"""
    EndMachine(1000)
    Quit()

def t801271202_1001():
    """State 0,2,3"""
    assert t801271202_x38()
    """State 1"""
    EndMachine(1001)
    Quit()

def t801271202_1101():
    """State 0,2,3"""
    assert t801271202_x39(flag8=12022725)
    """State 1"""
    EndMachine(1101)
    Quit()

def t801271202_1102():
    """State 0,2,3"""
    t801271202_x40(flag7=12029105)
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t801271202_1103():
    """State 0,2,3"""
    assert t801271202_x41(flag6=12029103)
    """State 1"""
    EndMachine(1103)
    Quit()

def t801271202_x0(actionbutton1=6000, flag13=6001, flag17=6000, flag18=6000, flag19=6000, flag20=6000, flag12=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag13) or GetEventFlag(flag17) or GetEventFlag(flag18) or GetEventFlag(flag19) or
                GetEventFlag(flag20))
        """State 4"""
        assert not GetEventFlag(flag12)
        """State 2"""
        if (GetEventFlag(flag12) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag13) and not GetEventFlag(flag17) and not GetEventFlag(flag18)
            and not GetEventFlag(flag19) and not GetEventFlag(flag20))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t801271202_x1():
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

def t801271202_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t801271202_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t801271202_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t801271202_x1()
    else:
        """State 4,7"""
        call = t801271202_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t801271202_x1()
    """State 9"""
    return 0

def t801271202_x4():
    """State 0,1"""
    assert t801271202_x1()
    """State 2"""
    return 0

def t801271202_x5(flag9=4803, flag10=4801, flag11=4802, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t801271202_x22(flag9=flag9, flag10=flag10, flag11=flag11, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag12=flag12, flag13=flag13, flag14=flag14,
                              flag15=flag15, flag16=flag16, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t801271202_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t801271202_x6(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag12=6000, flag13=6001, flag14=6000,
                  flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t801271202_x9(actionbutton1=actionbutton1, flag12=flag12, flag13=flag13, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t801271202_x13(val1=val1, z1=z1)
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
        elif GetEventFlag(flag16):
            Goto('L0')
        elif GetEventFlag(flag14) and not GetEventFlag(flag15) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t801271202_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t801271202_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t801271202_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t801271202_x7(val2=10, val3=12):
    """State 0,1"""
    call = t801271202_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t801271202_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t801271202_x8(flag9=4803, val2=10, val3=12):
    """State 0,8"""
    assert t801271202_x36()
    """State 1"""
    if GetEventFlag(flag9):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t801271202_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t801271202_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t801271202_x9(actionbutton1=6000, flag12=6000, flag13=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t801271202_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t801271202_x0(actionbutton1=actionbutton1, flag13=flag13, flag17=6000, flag18=6000, flag19=6000,
                flag20=6000, flag12=flag12))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801271202_x10(machine1=_, val6=_):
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

def t801271202_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t801271202_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t801271202_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t801271202_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t801271202_x12():
    """State 0,1"""
    assert t801271202_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t801271202_x13(val1=5, z1=1):
    """State 0,2"""
    assert t801271202_x23()
    """State 1"""
    call = t801271202_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t801271202_x25()
    """State 4"""
    return 0

def t801271202_x14():
    """State 0,1"""
    assert t801271202_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t801271202_x15(val5=12):
    """State 0,1"""
    call = t801271202_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t801271202_x26()
    """State 3"""
    return 0

def t801271202_x16():
    """State 0,1"""
    assert t801271202_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t801271202_x17(val2=10, val3=12):
    """State 0,5"""
    assert t801271202_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t801271202_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t801271202_x28()
    """Unused"""
    """State 6"""
    return 0

def t801271202_x18():
    """State 0,2"""
    call = t801271202_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t801271202_x19():
    """State 0,1"""
    assert t801271202_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t801271202_x20():
    """State 0,1"""
    assert t801271202_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t801271202_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t801271202_x22(flag9=4803, flag10=4801, flag11=4802, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t801271202_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag12=flag12, flag13=flag13, flag14=flag14, flag15=flag15, flag16=flag16, z1=z1,
                             z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag9):
            """State 3"""
            Label('L0')
            call = t801271202_x8(flag9=flag9, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag9):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag10) or GetEventFlag(flag11):
            """State 2"""
            call = t801271202_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag9):
                Goto('L0')
            elif not GetEventFlag(flag10) and not GetEventFlag(flag11):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t801271202_x35() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t801271202_x23():
    """State 0,1"""
    assert t801271202_x24()
    """State 2"""
    return 0

def t801271202_x24():
    """State 0,1"""
    assert t801271202_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t801271202_x25():
    """State 0,1"""
    call = t801271202_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t801271202_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801271202_x26():
    """State 0,1"""
    call = t801271202_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t801271202_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801271202_x27():
    """State 0,1"""
    call = t801271202_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t801271202_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801271202_x28():
    """State 0,1"""
    call = t801271202_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t801271202_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801271202_x29(text4=_, mode6=1):
    """State 0,4"""
    assert t801271202_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t801271202_x30(text3=_, mode5=1):
    """State 0,4"""
    assert t801271202_x31() and CheckSpecificPersonTalkHasEnded(0)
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

def t801271202_x31():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t801271202_x32():
    """State 0,1"""
    assert t801271202_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t801271202_x33(text2=80110000, flag1=12029100, mode4=1):
    """State 0,5"""
    assert t801271202_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
    """State 1"""
    # talk:80110000:"Mm? Ohh..."
    # talk:80110001:"A...custom...er?"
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

def t801271202_x34(text1=_, flag7=_, mode3=1):
    """State 0,5"""
    assert t801271202_x31() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag7, FlagState.On)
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

def t801271202_x35():
    """State 0,1"""
    assert t801271202_x1()
    """State 2"""
    return 0

def t801271202_x36():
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

def t801271202_x37(flag1=12029100, shop1=100925, shop2=100949, flag2=12029101, flag3=12029102, flag4=12029103,
                   flag5=12022720):
    """State 0,1"""
    RequestAnimation(20007, -1)
    def WhilePaused():
        RequestAnimation(20007, -1)
    def ExitPause():
        RequestAnimation(20007, -1)
    assert t801271202_x42(flag1=flag1, flag4=flag4)
    """State 2"""
    RequestAnimation(20007, -1)
    def WhilePaused():
        RequestAnimation(20007, -1)
    def ExitPause():
        RequestAnimation(20007, -1)
    assert t801271202_x43(shop1=shop1, shop2=shop2, flag5=flag5, flag2=flag2, flag3=flag3, flag4=flag4)
    """State 3"""
    return 0

def t801271202_x38():
    """State 0,1"""
    # talk:80182200:"G-good...bye..."
    # talk:80182201:"Dear...customer..."
    assert t801271202_x30(text3=80182200, mode5=1)
    """State 2"""
    return 0

def t801271202_x39(flag8=12022725):
    """State 0,3"""
    if not GetEventFlag(flag8):
        """State 1,4"""
        # talk:80182000:"A-agh!"
        # talk:80182001:"S...stop"
        assert t801271202_x34(text1=80182000, flag7=flag8, mode3=1)
    else:
        """State 2,5"""
        # talk:80182010:"P...please, s...stop"
        assert t801271202_x34(text1=80182010, flag7=flag8, mode3=1)
    """State 6"""
    return 0

def t801271202_x40(flag7=12029105):
    """State 0,2"""
    if not GetEventFlag(flag7):
        """State 3,5"""
        # talk:80182100:"E...enough"
        # talk:80182101:"M...melt away..."
        assert t801271202_x34(text1=80182100, flag7=flag7, mode3=1)
    else:
        """State 4"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 6"""
    return 0

def t801271202_x41(flag6=12029103):
    """State 0"""
    if not GetEventFlag(flag6):
        """State 1,3"""
        # talk:80182300:"But, why...?"
        # talk:80182301:"Kind...sir..."
        assert t801271202_x30(text3=80182300, mode5=1)
    else:
        """State 2,4"""
        # talk:80182400:"You've always..."
        # talk:80182401:"been...too kind..."
        assert t801271202_x30(text3=80182400, mode5=1)
    """State 5"""
    return 0

def t801271202_x42(flag1=12029100, flag4=12029103):
    """State 0"""
    if not GetEventFlag(flag1):
        """State 1,5"""
        # talk:80110000:"Mm? Ohh..."
        # talk:80110001:"A...custom...er?"
        assert t801271202_x33(text2=80110000, flag1=flag1, mode4=1)
    elif not GetEventFlag(flag4):
        """State 2,6"""
        # talk:80110100:"Hello...again..."
        # talk:80110101:"G-good...customer..."
        assert t801271202_x29(text4=80110100, mode6=1)
    else:
        """State 3,4"""
        # talk:80110200:"Hello...again..."
        # talk:80110201:"You...g-good customer..."
        assert t801271202_x29(text4=80110200, mode6=1)
    """State 7"""
    return 0

def t801271202_x43(shop1=100925, shop2=100949, flag5=12022720, flag2=12029101, flag3=12029102, flag4=12029103):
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
            """State 12"""
            if DidYouDoSomethingInTheMenu(0):
                """State 11"""
                if not GetEventFlag(flag5):
                    """State 13"""
                    SetEventFlag(flag5, FlagState.On)
                    if not GetEventFlag(flag2):
                        """State 15"""
                        SetEventFlag(flag2, FlagState.On)
                    elif not GetEventFlag(flag3):
                        """State 14"""
                        SetEventFlag(flag3, FlagState.On)
                    else:
                        """State 16"""
                        SetEventFlag(flag4, FlagState.On)
                else:
                    pass
            else:
                pass
        elif GetTalkListEntryResult() == 2:
            """State 9"""
            OpenSellShop(-1, -1)
            """State 8"""
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        else:
            """State 10,17"""
            # talk:80110300:"G-good...bye..."
            # talk:80110301:"Till nex...t-time..."
            assert t801271202_x29(text4=80110300, mode6=1)
            """State 18"""
            return 0

