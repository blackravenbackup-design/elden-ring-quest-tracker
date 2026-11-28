# -*- coding: utf-8 -*-
def t801216000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t801216000_x5(flag8=4773, flag9=4771, flag10=4772, val3=5, val4=10, val5=12, val6=10, val7=12, actionbutton1=6000,
                  flag11=6000, flag12=6001, flag13=6000, flag14=6000, flag15=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1)
    Quit()

def t801216000_1000():
    """State 0,2,3"""
    assert t801216000_x37(flag5=1037549250, shop1=100775, shop2=100799)
    """State 1"""
    EndMachine(1000)
    Quit()

def t801216000_1001():
    """State 0,2,3"""
    assert t801216000_x38()
    """State 1"""
    EndMachine(1001)
    Quit()

def t801216000_1101():
    """State 0,2,3"""
    assert t801216000_x39(flag7=1037542715)
    """State 1"""
    EndMachine(1101)
    Quit()

def t801216000_1102():
    """State 0,2,3"""
    t801216000_x40(flag6=1037549255)
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t801216000_1103():
    """State 0,2,3"""
    assert t801216000_x41()
    """State 1"""
    EndMachine(1103)
    Quit()

def t801216000_2000():
    """State 0,2,3"""
    assert t801216000_x42(flag1=1037542712, flag2=1037542716, flag3=1037542717, val1=28, val2=18.1, flag4=1037549250)
    """State 1"""
    EndMachine(2000)
    Quit()

def t801216000_x0(actionbutton1=6000, flag12=6001, flag16=6000, flag17=6000, flag18=6000, flag19=6000, flag11=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag12) or GetEventFlag(flag16) or GetEventFlag(flag17) or GetEventFlag(flag18) or
                GetEventFlag(flag19))
        """State 4"""
        assert not GetEventFlag(flag11)
        """State 2"""
        if (GetEventFlag(flag11) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag12) and not GetEventFlag(flag16) and not GetEventFlag(flag17)
            and not GetEventFlag(flag18) and not GetEventFlag(flag19))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t801216000_x1():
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

def t801216000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t801216000_x3(val4=10, val5=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val4 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t801216000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t801216000_x1()
    else:
        """State 4,7"""
        call = t801216000_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t801216000_x1()
    """State 9"""
    return 0

def t801216000_x4():
    """State 0,1"""
    assert t801216000_x1()
    """State 2"""
    return 0

def t801216000_x5(flag8=4773, flag9=4771, flag10=4772, val3=5, val4=10, val5=12, val6=10, val7=12, actionbutton1=6000,
                  flag11=6000, flag12=6001, flag13=6000, flag14=6000, flag15=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t801216000_x22(flag8=flag8, flag9=flag9, flag10=flag10, val3=val3, val4=val4, val5=val5, val6=val6,
                              val7=val7, actionbutton1=actionbutton1, flag11=flag11, flag12=flag12, flag13=flag13,
                              flag14=flag14, flag15=flag15, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t801216000_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t801216000_x6(val3=5, val4=10, val5=12, val6=10, val7=12, actionbutton1=6000, flag11=6000, flag12=6001, flag13=6000,
                  flag14=6000, flag15=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t801216000_x9(actionbutton1=actionbutton1, flag11=flag11, flag12=flag12, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t801216000_x13(val3=val3, z1=z1)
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
        elif GetEventFlag(flag15):
            Goto('L0')
        elif GetEventFlag(flag13) and not GetEventFlag(flag14) and GetDistanceToPlayer() < val6:
            """State 5"""
            call = t801216000_x15(val7=val7)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val7 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t801216000_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t801216000_x11(val4=val4, val5=val5)
    """Unused"""
    """State 7"""
    return 0

def t801216000_x7(val4=10, val5=12):
    """State 0,1"""
    call = t801216000_x17(val4=val4, val5=val5)
    assert IsPlayerDead()
    """State 2"""
    t801216000_x3(val4=val4, val5=val5)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t801216000_x8(flag8=4773, val4=10, val5=12):
    """State 0,8"""
    assert t801216000_x36()
    """State 1"""
    if GetEventFlag(flag8):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val4:
            """State 4,6"""
            call = t801216000_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t801216000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t801216000_x9(actionbutton1=6000, flag11=6000, flag12=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t801216000_x10(machine1=2000, val8=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t801216000_x0(actionbutton1=actionbutton1, flag12=flag12, flag16=6000, flag17=6000, flag18=6000,
                flag19=6000, flag11=flag11))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801216000_x10(machine1=_, val8=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val8
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t801216000_x11(val4=10, val5=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t801216000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val4:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t801216000_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t801216000_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t801216000_x12():
    """State 0,1"""
    assert t801216000_x10(machine1=1101, val8=1101)
    """State 2"""
    return 0

def t801216000_x13(val3=5, z1=1):
    """State 0,2"""
    assert t801216000_x23()
    """State 1"""
    call = t801216000_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t801216000_x25()
    """State 4"""
    return 0

def t801216000_x14():
    """State 0,1"""
    assert t801216000_x10(machine1=1000, val8=1000)
    """State 2"""
    return 0

def t801216000_x15(val7=12):
    """State 0,1"""
    call = t801216000_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val7 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t801216000_x26()
    """State 3"""
    return 0

def t801216000_x16():
    """State 0,1"""
    assert t801216000_x10(machine1=1100, val8=1100)
    """State 2"""
    return 0

def t801216000_x17(val4=10, val5=12):
    """State 0,5"""
    assert t801216000_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val4
        """State 3"""
        call = t801216000_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t801216000_x28()
    """Unused"""
    """State 6"""
    return 0

def t801216000_x18():
    """State 0,2"""
    call = t801216000_x10(machine1=1102, val8=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t801216000_x19():
    """State 0,1"""
    assert t801216000_x10(machine1=1001, val8=1001)
    """State 2"""
    return 0

def t801216000_x20():
    """State 0,1"""
    assert t801216000_x10(machine1=1103, val8=1103)
    """State 2"""
    return 0

def t801216000_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t801216000_x22(flag8=4773, flag9=4771, flag10=4772, val3=5, val4=10, val5=12, val6=10, val7=12, actionbutton1=6000,
                   flag11=6000, flag12=6001, flag13=6000, flag14=6000, flag15=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t801216000_x6(val3=val3, val4=val4, val5=val5, val6=val6, val7=val7, actionbutton1=actionbutton1,
                             flag11=flag11, flag12=flag12, flag13=flag13, flag14=flag14, flag15=flag15, z1=z1,
                             z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag8):
            """State 3"""
            Label('L0')
            call = t801216000_x8(flag8=flag8, val4=val4, val5=val5)
            if not CheckSelfDeath() and not GetEventFlag(flag8):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag9) or GetEventFlag(flag10):
            """State 2"""
            call = t801216000_x7(val4=val4, val5=val5)
            if CheckSelfDeath() or GetEventFlag(flag8):
                Goto('L0')
            elif not GetEventFlag(flag9) and not GetEventFlag(flag10):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t801216000_x35() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t801216000_x23():
    """State 0,1"""
    assert t801216000_x24()
    """State 2"""
    return 0

def t801216000_x24():
    """State 0,1"""
    assert t801216000_x10(machine1=1104, val8=1104)
    """State 2"""
    return 0

def t801216000_x25():
    """State 0,1"""
    call = t801216000_x10(machine1=1201, val8=1201)
    if call.Get() == 1:
        """State 2"""
        assert t801216000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801216000_x26():
    """State 0,1"""
    call = t801216000_x10(machine1=1300, val8=1300)
    if call.Get() == 1:
        """State 2"""
        assert t801216000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801216000_x27():
    """State 0,1"""
    call = t801216000_x10(machine1=1301, val8=1301)
    if call.Get() == 1:
        """State 2"""
        assert t801216000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801216000_x28():
    """State 0,1"""
    call = t801216000_x10(machine1=1302, val8=1302)
    if call.Get() == 1:
        """State 2"""
        assert t801216000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t801216000_x29(text4=80100300, mode6=1):
    """State 0,4"""
    assert t801216000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:80100300:"Ahh, hello."
    # talk:80100301:"How nice of you to stop by, again."
    # talk:80100302:"Please, buy something, won't you?"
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

def t801216000_x30(text3=_, mode5=1):
    """State 0,4"""
    assert t801216000_x31() and CheckSpecificPersonTalkHasEnded(0)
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

def t801216000_x31():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t801216000_x32():
    """State 0,1"""
    assert t801216000_x10(machine1=1002, val8=1002)
    """State 2"""
    return 0

def t801216000_x33(text2=80100200, flag5=1037549250, mode4=1):
    """State 0,5"""
    assert t801216000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag5, FlagState.On)
    """State 1"""
    # talk:80100200:"Welcome..."
    # talk:80100201:"Valued customer... Come trade, in our wandering emporium."
    # talk:80100202:"Please, buy something..."
    # talk:80100203:"I'm hungry. I've been hungry so long. Please."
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

def t801216000_x34(text1=_, flag1=_, mode3=1):
    """State 0,5"""
    assert t801216000_x31() and CheckSpecificPersonTalkHasEnded(0)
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

def t801216000_x35():
    """State 0,1"""
    assert t801216000_x1()
    """State 2"""
    return 0

def t801216000_x36():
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

def t801216000_x37(flag5=1037549250, shop1=100775, shop2=100799):
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(20008, -1)
    assert t801216000_x43(flag5=flag5)
    """State 2"""
    def WhilePaused():
        RequestAnimation(20008, -1)
    assert t801216000_x44(shop1=shop1, shop2=shop2)
    """State 3"""
    return 0

def t801216000_x38():
    """State 0,1"""
    # talk:80180200:"Dirty little thief..."
    assert t801216000_x30(text3=80180200, mode5=1)
    """State 2"""
    return 0

def t801216000_x39(flag7=1037542715):
    """State 0,2"""
    if not GetEventFlag(flag7):
        """State 1,4"""
        # talk:80180000:"Agh! "
        assert t801216000_x34(text1=80180000, flag1=flag7, mode3=1)
    else:
        """State 3,5"""
        # talk:80180010:"Please! Stop this, good customer!"
        assert t801216000_x34(text1=80180010, flag1=flag7, mode3=1)
    """State 6"""
    return 0

def t801216000_x40(flag6=1037549255):
    """State 0,2"""
    if not GetEventFlag(flag6):
        """State 3,5"""
        # talk:80180100:"Bollocks! What the devil's wrong with you!"
        assert t801216000_x34(text1=80180100, flag1=flag6, mode3=1)
    else:
        """State 4"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 6"""
    return 0

def t801216000_x41():
    """State 0,1"""
    # talk:80180300:"You dirty little thief..."
    # talk:80180301:"Melt away with the rest of it..."
    assert t801216000_x30(text3=80180300, mode5=1)
    """State 2"""
    return 0

def t801216000_x42(flag1=1037542712, flag2=1037542716, flag3=1037542717, val1=28, val2=18.1, flag4=1037549250):
    """State 0,1"""
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    assert t801216000_x45(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, flag4=flag4)
    """State 2"""
    return 0

def t801216000_x43(flag5=1037549250):
    """State 0,1"""
    if not GetEventFlag(flag5):
        """State 3"""
        # talk:80100200:"Welcome..."
        # talk:80100201:"Valued customer... Come trade, in our wandering emporium."
        # talk:80100202:"Please, buy something..."
        # talk:80100203:"I'm hungry. I've been hungry so long. Please."
        assert t801216000_x33(text2=80100200, flag5=flag5, mode4=1)
    else:
        """State 2"""
        # talk:80100300:"Ahh, hello."
        # talk:80100301:"How nice of you to stop by, again."
        # talk:80100302:"Please, buy something, won't you?"
        assert t801216000_x29(text4=80100300, mode6=1)
    """State 4"""
    return 0

def t801216000_x44(shop1=100775, shop2=100799):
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
            return 0

def t801216000_x45(flag1=1037542712, flag2=1037542716, flag3=1037542717, val1=28, val2=18.1, flag4=1037549250):
    """State 0"""
    while True:
        """State 1"""
        # actionbutton:6000:"Talk"
        call = t801216000_x0(actionbutton1=6000, flag12=6001, flag16=6000, flag17=6000, flag18=6000, flag19=6000,
                             flag11=6000)
        if call.Done():
            break
        elif GetDistanceToPlayer() < val2 and not GetEventFlag(flag1) and not GetEventFlag(flag4):
            """State 2"""
            # talk:80100100:"Ahh, welcome...dear customer."
            # talk:80100101:"Yes, right this way... Right this way..."
            assert t801216000_x34(text1=80100100, flag1=flag1, mode3=1)
        elif GetEventFlag(flag2) and not GetEventFlag(flag3) and GetDistanceToPlayer() < 10:
            """State 3"""
            # talk:80180010:"Please! Stop this, good customer!"
            assert t801216000_x34(text1=80180010, flag1=flag3, mode3=1)
        elif GetDistanceToPlayer() > val1 and not CheckSpecificPersonTalkHasEnded(0):
            """State 4"""
            assert t801216000_x2()
    """State 5"""
    return 0

