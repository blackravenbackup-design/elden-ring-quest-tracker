# -*- coding: utf-8 -*-
def t300001600_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t300001600_x6(flag2=3103, flag3=3101, flag4=3102, val2=5, val3=10, val4=12, val5=10, val6=12, actionbutton1=6000,
                  flag5=6000, flag6=6001, flag7=6000, flag8=6000, flag9=6000, z2=1, z3=1000000, z4=1000000, z5=1000000,
                  mode1=1, mode2=1)
    Quit()

def t300001600_1000():
    """State 0,2,3"""
    assert t300001600_x36()
    """State 1"""
    EndMachine(1000)
    Quit()

def t300001600_2000():
    """State 0,2,3"""
    assert t300001600_x37(val1=10, z1=12)
    """State 1"""
    EndMachine(2000)
    Quit()

def t300001600_x0(actionbutton1=_, flag6=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag5=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag6) or GetEventFlag(flag10) or GetEventFlag(flag11) or GetEventFlag(flag12) or
                GetEventFlag(flag13))
        """State 4"""
        assert not GetEventFlag(flag5)
        """State 2"""
        if (GetEventFlag(flag5) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag6) and not GetEventFlag(flag10) and not GetEventFlag(flag11)
            and not GetEventFlag(flag12) and not GetEventFlag(flag13))):
            pass
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t300001600_x1():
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

def t300001600_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t300001600_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t300001600_x4(val3=10, val4=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val3 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t300001600_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t300001600_x1()
    else:
        """State 4,7"""
        call = t300001600_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t300001600_x1()
    """State 9"""
    return 0

def t300001600_x5():
    """State 0,1"""
    assert t300001600_x1()
    """State 2"""
    return 0

def t300001600_x6(flag2=3103, flag3=3101, flag4=3102, val2=5, val3=10, val4=12, val5=10, val6=12, actionbutton1=6000,
                  flag5=6000, flag6=6001, flag7=6000, flag8=6000, flag9=6000, z2=1, z3=1000000, z4=1000000, z5=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t300001600_x23(flag2=flag2, flag3=flag3, flag4=flag4, val2=val2, val3=val3, val4=val4, val5=val5,
                              val6=val6, actionbutton1=actionbutton1, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8,
                              flag9=flag9, z2=z2, z3=z3, z4=z4, z5=z5, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t300001600_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t300001600_x7(val2=5, val3=10, val4=12, val5=10, val6=12, actionbutton1=6000, flag5=6000, flag6=6001, flag7=6000,
                  flag8=6000, flag9=6000, z2=1, z3=1000000, z4=1000000, z5=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t300001600_x10(actionbutton1=actionbutton1, flag5=flag5, flag6=flag6, z3=z3, z4=z4, z5=z5)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t300001600_x14(val2=val2, z2=z2)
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
        elif GetEventFlag(flag9):
            Goto('L0')
        elif GetEventFlag(flag7) and not GetEventFlag(flag8) and GetDistanceToPlayer() < val5:
            """State 5"""
            call = t300001600_x16(val6=val6)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val6 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t300001600_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t300001600_x12(val3=val3, val4=val4)
    """Unused"""
    """State 7"""
    return 0

def t300001600_x8(val3=10, val4=12):
    """State 0,1"""
    call = t300001600_x18(val3=val3, val4=val4)
    assert IsPlayerDead()
    """State 2"""
    t300001600_x4(val3=val3, val4=val4)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t300001600_x9(flag2=3103, val3=10, val4=12):
    """State 0,8"""
    assert t300001600_x35()
    """State 1"""
    if GetEventFlag(flag2):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val3:
            """State 4,6"""
            call = t300001600_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t300001600_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t300001600_x10(actionbutton1=6000, flag5=6000, flag6=6001, z3=1000000, z4=1000000, z5=1000000):
    """State 0,1"""
    call = t300001600_x11(machine1=2000, val7=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t300001600_x0(actionbutton1=actionbutton1, flag6=flag6, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag5=flag5))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t300001600_x11(machine1=_, val7=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val7
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t300001600_x12(val3=10, val4=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t300001600_x1()
    """State 3"""
    if GetDistanceToPlayer() < val3:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t300001600_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t300001600_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t300001600_x13():
    """State 0,1"""
    assert t300001600_x11(machine1=1101, val7=1101)
    """State 2"""
    return 0

def t300001600_x14(val2=5, z2=1):
    """State 0,2"""
    assert t300001600_x24()
    """State 1"""
    call = t300001600_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val2 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t300001600_x26()
    """State 4"""
    return 0

def t300001600_x15():
    """State 0,1"""
    assert t300001600_x11(machine1=1000, val7=1000)
    """State 2"""
    return 0

def t300001600_x16(val6=12):
    """State 0,1"""
    call = t300001600_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val6 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t300001600_x27()
    """State 3"""
    return 0

def t300001600_x17():
    """State 0,1"""
    assert t300001600_x11(machine1=1100, val7=1100)
    """State 2"""
    return 0

def t300001600_x18(val3=10, val4=12):
    """State 0,5"""
    assert t300001600_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val3
        """State 3"""
        call = t300001600_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t300001600_x29()
    """Unused"""
    """State 6"""
    return 0

def t300001600_x19():
    """State 0,2"""
    call = t300001600_x11(machine1=1102, val7=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t300001600_x20():
    """State 0,1"""
    assert t300001600_x11(machine1=1001, val7=1001)
    """State 2"""
    return 0

def t300001600_x21():
    """State 0,1"""
    assert t300001600_x11(machine1=1103, val7=1103)
    """State 2"""
    return 0

def t300001600_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t300001600_x23(flag2=3103, flag3=3101, flag4=3102, val2=5, val3=10, val4=12, val5=10, val6=12, actionbutton1=6000,
                   flag5=6000, flag6=6001, flag7=6000, flag8=6000, flag9=6000, z2=1, z3=1000000, z4=1000000, z5=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t300001600_x7(val2=val2, val3=val3, val4=val4, val5=val5, val6=val6, actionbutton1=actionbutton1,
                             flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9, z2=z2, z3=z3, z4=z4,
                             z5=z5, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag2):
            """State 3"""
            Label('L0')
            call = t300001600_x9(flag2=flag2, val3=val3, val4=val4)
            if not CheckSelfDeath() and not GetEventFlag(flag2):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag3) or GetEventFlag(flag4):
            """State 2"""
            call = t300001600_x8(val3=val3, val4=val4)
            if CheckSelfDeath() or GetEventFlag(flag2):
                Goto('L0')
            elif not GetEventFlag(flag3) and not GetEventFlag(flag4):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t300001600_x34() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t300001600_x24():
    """State 0,1"""
    assert t300001600_x25()
    """State 2"""
    return 0

def t300001600_x25():
    """State 0,1"""
    assert t300001600_x11(machine1=1104, val7=1104)
    """State 2"""
    return 0

def t300001600_x26():
    """State 0,1"""
    call = t300001600_x11(machine1=1201, val7=1201)
    if call.Get() == 1:
        """State 2"""
        assert t300001600_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t300001600_x27():
    """State 0,1"""
    call = t300001600_x11(machine1=1300, val7=1300)
    if call.Get() == 1:
        """State 2"""
        assert t300001600_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t300001600_x28():
    """State 0,1"""
    call = t300001600_x11(machine1=1301, val7=1301)
    if call.Get() == 1:
        """State 2"""
        assert t300001600_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t300001600_x29():
    """State 0,1"""
    call = t300001600_x11(machine1=1302, val7=1302)
    if call.Get() == 1:
        """State 2"""
        assert t300001600_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t300001600_x30(text1=_, mode4=1):
    """State 0,4"""
    assert t300001600_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t300001600_x31(text2=30080200, mode3=1):
    """State 0,4"""
    assert t300001600_x32() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:30080200:"Ahh, my lord..."
    # talk:30080201:"Rykard..."
    TalkToPlayer(text2, -1, -1, 1)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t300001600_x32():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t300001600_x33():
    """State 0,1"""
    assert t300001600_x11(machine1=1002, val7=1002)
    """State 2"""
    return 0

def t300001600_x34():
    """State 0,1"""
    assert t300001600_x1()
    """State 2"""
    return 0

def t300001600_x35():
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

def t300001600_x36():
    """State 0,1"""
    if GetEventFlag(3105):
        """State 3"""
        assert t300001600_x38()
    elif GetEventFlag(3106):
        """State 4"""
        assert t300001600_x39()
    elif GetEventFlag(3107):
        """State 5"""
        assert t300001600_x40()
    elif GetEventFlag(3108):
        """State 6"""
        assert t300001600_x41()
    elif GetEventFlag(3109):
        """State 7"""
        assert t300001600_x42()
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t300001600_x37(val1=10, z1=12):
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(3109):
            """State 2,7"""
            call = t300001600_x57(val1=val1, z1=z1)
            if call.Done():
                break
            elif not GetEventFlag(3109):
                pass
        elif not GetEventFlag(16009258):
            """State 3,6"""
            # actionbutton:6000:"Talk"
            call = t300001600_x0(actionbutton1=6000, flag6=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                                 flag5=6000)
            if call.Done():
                break
            elif GetEventFlag(3109):
                pass
        else:
            """State 4,5"""
            Quit()
    """State 8"""
    return 0

def t300001600_x38():
    """State 0,1"""
    if GetEventFlag(16009208):
        """State 4,8"""
        # talk:30007700:"The drawing room is through the hall."
        # talk:30007701:"Use the key I handed you, and make yourself comfortable."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t300001600_x30(text1=30007700, mode4=1)
    elif GetEventFlag(1038519205) and not GetEventFlag(16009206):
        """State 2,6"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t300001600_x43()
    elif not GetEventFlag(1038519205) and not GetEventFlag(16009206):
        """State 3,7"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t300001600_x45()
    else:
        """State 5,9"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t300001600_x49()
    """State 10"""
    return 0

def t300001600_x39():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90300, -1)
    assert t300001600_x50()
    """State 2"""
    return 0

def t300001600_x40():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90300, -1)
    assert t300001600_x44()
    """State 2"""
    return 0

def t300001600_x41():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90300, -1)
    assert t300001600_x46()
    """State 2"""
    return 0

def t300001600_x42():
    """State 0,7"""
    call = t300001600_x47()
    if call.Get() == 1:
        """State 1"""
        if not GetEventFlag(16009255) and GetEventFlag(16009208):
            """State 2,8"""
            # talk:30005000:"Oh, you..."
            # talk:30005001:"Allow me some time."
            # talk:30005002:"Our Lord's carcass is vast, and not easily consumed."
            # talk:30005003:"Dear Rykard, please find purchase within me,"
            # talk:30005004:"I wish to be your serpent; your family."
            # talk:30005005:"One day, let us devour the gods together."
            assert t300001600_x30(text1=30005000, mode4=1)
            """State 5"""
            SetEventFlag(16009255, FlagState.On)
        elif not GetEventFlag(16002703) and GetEventFlag(16009208):
            """State 3,9"""
            # talk:30020200:"Oh, you..."
            # talk:30020201:"Allow me some time."
            # talk:30020202:"Our lord's carcass is not easily consumed."
            assert t300001600_x30(text1=30020200, mode4=1)
        else:
            """State 4,10"""
            # talk:30005100:"Dear Rykard, please find purchase within me,"
            # talk:30005101:"I wish to be your serpent; your family."
            # talk:30005102:"One day, let us devour the gods together."
            assert t300001600_x30(text1=30005100, mode4=1)
            Goto('L0')
        """State 6"""
        SetEventFlag(16002703, FlagState.On)
    elif call.Done():
        pass
    """State 11"""
    Label('L0')
    return 0

def t300001600_x43():
    """State 0,10"""
    # talk:30000100:"Brave Tarnished, welcome to the Volcano Manor."
    # talk:30000101:"I am Tanith, the proprietress of this house."
    # talk:30000102:"Rya spoke well of you."
    # talk:30000103:""A warrior of promise," I believe she said."
    # talk:30000104:"Perhaps you are prepared to make a commitment."
    # talk:30000105:"Will you join us here at the Volcano Manor, and resist the tide?"
    # talk:30000106:"Why accept the burden of their grace, or be fooled by the dogmatic ramblings of the Fingers?"
    # talk:30000107:"Rise with us, against the Erdtree."
    assert t300001600_x30(text1=30000100, mode4=1)
    """State 2"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 1"""
    # action:23001000:"Join Volcano Manor"
    AddTalkListData(1, 23001000, -1)
    # action:23001001:"Don't join"
    AddTalkListData(2, 23001001, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,13"""
        # talk:30000200:"Interesting. Your decision is most welcome."
        # talk:30000201:"Now you belong to the Volcano Manor family."
        # talk:30000202:"The drawing room lies down the hall. Make yourself comfortable."
        # talk:30000203:"But be sure to earn your keep."
        assert t300001600_x30(text1=30000200, mode4=1)
        """State 14"""
        assert t300001600_x56()
        """State 9"""
        SetEventFlag(16009207, FlagState.On)
        """State 11"""
        # lot:100720:Drawing-Room Key
        assert t300001600_x3(lot1=100720)
    elif GetTalkListEntryResult() == 2:
        """State 6,12"""
        # talk:30000300:"Well. That is unfortunate."
        # talk:30000301:"Rya will be disappointed, but I won't twist your arm."
        # talk:30000302:"Now, time for you to leave, I should think."
        # talk:30000303:"Let this intersection of our paths be the last."
        assert t300001600_x30(text1=30000300, mode4=1)
        """State 8"""
        SetEventFlag(16009206, FlagState.On)
    else:
        """State 7"""
        pass
    """State 15"""
    return 0

def t300001600_x44():
    """State 0,12"""
    assert t300001600_x48()
    """State 2"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 3"""
    # action:23001004:"See the Lord"
    AddTalkListData(1, 23001004, -1)
    # action:23001005:"Don't see the Lord"
    AddTalkListData(2, 23001005, -1)
    """State 4"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 1"""
    if GetTalkListEntryResult() == 1:
        """State 5,13"""
        # talk:30003100:"Yes, as it should be."
        # talk:30003101:"Now, close your eyes for a moment."
        # talk:30003102:"I will transport you to the Lord's chamber."
        assert t300001600_x30(text1=30003100, mode4=1)
        """State 8"""
        SetEventFlag(16009235, FlagState.On)
        """State 11,9"""
        SetEventFlag(16009213, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 6,14"""
        # talk:30003200:"I see... Well, I cannot make you take the leap."
        # talk:30003201:"But do know this."
        # talk:30003202:"To follow the path of valour, an audience with our Lord is essential."
        # talk:30003203:"In order to defy this debasement, and rise up against the Erdtree."
        # talk:30003204:"Like a true recusant of the Volcano Manor."
        assert t300001600_x30(text1=30003200, mode4=1)
        """State 10"""
        SetEventFlag(16009236, FlagState.On)
    else:
        """State 7"""
        pass
    """State 15"""
    return 0

def t300001600_x45():
    """State 0,9"""
    # talk:30000400:"Aren't you precocious."
    # talk:30000401:"We rarely receive visitors to the Volcano Manor without invitation."
    # talk:30000402:"Fascinating. And not unlike another guest we had long ago…"
    # talk:30000403:"So, Tarnished, have you ever harboured doubts?"
    # talk:30000404:"About the burden of grace, and the dogmatic ramblings of the Fingers?"
    # talk:30000405:"If you have, why not join the Volcano Manor, and fight with us?"
    # talk:30000406:"Rise with us, against the Erdtree."
    assert t300001600_x30(text1=30000400, mode4=1)
    """State 2"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 1"""
    # action:23001000:"Join Volcano Manor"
    AddTalkListData(1, 23001000, -1)
    # action:23001001:"Don't join"
    AddTalkListData(2, 23001001, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,11"""
        # talk:30000500:"Your decision is most welcome."
        # talk:30000501:"Now you belong to the Volcano Manor family."
        # talk:30000502:"The drawing room lies down the hall. Make yourself comfortable."
        # talk:30000503:"I am Tanith, the proprietress of this house. An honour to have you."
        assert t300001600_x30(text1=30000500, mode4=1)
        """State 13"""
        assert t300001600_x56()
        """State 10"""
        # lot:100720:Drawing-Room Key
        assert t300001600_x3(lot1=100720)
    elif GetTalkListEntryResult() == 2:
        """State 6,12"""
        # talk:30000600:"Well. That is unfortunate."
        # talk:30000601:"Now, time for you to leave, I should think."
        # talk:30000602:"Let this intersection of our paths be the last."
        assert t300001600_x30(text1=30000600, mode4=1)
        """State 8"""
        SetEventFlag(16009206, FlagState.On)
    else:
        """State 7"""
        pass
    """State 14"""
    return 0

def t300001600_x46():
    """State 0,1"""
    if not GetEventFlag(16009245):
        """State 3,8"""
        # talk:30004000:"You..."
        # talk:30004001:"It's true then. You've defeated our Lord."
        # talk:30004002:"No, I must thank you. Our Lord was yet weak. You have taught us that."
        # talk:30004003:"Defeat is not the end. Our Lord is immortal, and will one day rise again, stronger."
        # talk:30004004:"Until then, I must stay the path, and do my part."
        assert t300001600_x30(text1=30004000, mode4=1)
        """State 6"""
        SetEventFlag(16009245, FlagState.On)
    elif not GetEventFlag(16009246):
        """State 2,7"""
        # talk:30004100:"I will leave the Volcano Manor before long."
        # talk:30004101:"I suggest you do the same."
        # talk:30004102:"I will miss these encounters."
        # talk:30004103:"The champion who walks the tainted path shines all the more."
        # talk:30004104:"I always was an admirer."
        assert t300001600_x30(text1=30004100, mode4=1)
        """State 5"""
        SetEventFlag(16009246, FlagState.On)
    else:
        """State 4,9"""
        # talk:30020000:"This is farewell."
        # talk:30020001:"Perhaps we will meet again, along the path."
        assert t300001600_x30(text1=30020000, mode4=1)
    """State 10"""
    return 0

def t300001600_x47():
    """State 0,1"""
    # goods:8168:Dancer's Castanets
    if ComparePlayerInventoryNumber(ItemType.Goods, 8168, CompareType.GreaterOrEqual, 1, False) and not GetEventFlag(16009256):
        """State 2,4"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 5"""
        # action:23001012:"Give the Dancer's Castanets"
        AddTalkListData(1, 23001012, -1)
        # action:23001013:"Don't give them"
        AddTalkListData(2, 23001013, -1)
        """State 6"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 7"""
        if GetTalkListEntryResult() == 1:
            """State 8,11"""
            SetEventFlag(16009256, FlagState.On)
            """State 12"""
            # goods:8168:Dancer's Castanets
            PlayerEquipmentQuantityChange(ItemType.Goods, 8168, -1)
            """State 13"""
            # talk:30020100:"What is it?"
            # talk:30020101:"I have no need of that."
            # talk:30020102:"I must continue devouring my beloved lord..."
            def WhilePaused():
                RequestAnimation(90305, -1)
            assert t300001600_x30(text1=30020100, mode4=1)
        elif GetTalkListEntryResult() == 2:
            """State 9"""
            Goto('L0')
        else:
            """State 10"""
            pass
        """State 14"""
        return 0
    else:
        """State 3"""
        pass
    """State 15"""
    Label('L0')
    return 1

def t300001600_x48():
    """State 0,1"""
    if not GetEventFlag(16009237):
        """State 2,7"""
        # talk:30003000:"I see that you've stayed the path of champions."
        # talk:30003001:"This is your usual reward. Please, take it."
        assert t300001600_x30(text1=30003000, mode4=1)
        """State 5"""
        SetEventFlag(16009237, FlagState.On)
        """State 9"""
        # lot:100780:Taker's Cameo
        assert t300001600_x3(lot1=100780)
        """State 10"""
        # talk:30003005:"Perhaps you are ready. Might you see our Lord?"
        # talk:30003006:"Our Lord will no doubt welcome you. Another kindred spirit, treading the path of champions."
        assert t300001600_x30(text1=30003005, mode4=1)
    elif GetEventFlag(16009237) and not GetEventFlag(16009236) and not GetEventFlag(16009235):
        """State 6,11"""
        # talk:30003005:"Perhaps you are ready. Might you see our Lord?"
        # talk:30003006:"Our Lord will no doubt welcome you. Another kindred spirit, treading the path of champions."
        assert t300001600_x30(text1=30003005, mode4=1)
    elif (GetEventFlag(16009236) or GetEventFlag(16009235)) and not GetEventFlag(16000801):
        """State 3,8"""
        # talk:30003300:"Won't you consider having an audience with our Lord?"
        # talk:30003301:"Our Lord will no doubt welcome you. Another kindred spirit, treading the path of champions."
        assert t300001600_x30(text1=30003300, mode4=1)
    else:
        """State 4"""
        pass
    """State 12"""
    return 0

def t300001600_x49():
    """State 0,13"""
    # talk:30000800:"What's this?"
    # talk:30000801:"Have you reconsidered the prospect?"
    # talk:30000802:"Of rising with us, against the Erdtree?"
    assert t300001600_x30(text1=30000800, mode4=1)
    """State 2"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 1"""
    # action:23001000:"Join Volcano Manor"
    AddTalkListData(1, 23001000, -1)
    # action:23001001:"Don't join"
    AddTalkListData(2, 23001001, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,16"""
        # talk:30000900:"Very well."
        # talk:30000901:"Your decision is most welcome."
        # talk:30000902:"Now you belong to the Volcano Manor family."
        # talk:30000903:"The drawing room lies down the hall. Make yourself comfortable."
        assert t300001600_x30(text1=30000900, mode4=1)
        """State 17"""
        assert t300001600_x56()
        """State 10"""
        if GetEventFlag(1038519205):
            """State 11,9"""
            SetEventFlag(16009207, FlagState.On)
        else:
            """State 12"""
            pass
        """State 14"""
        # lot:100720:Drawing-Room Key
        assert t300001600_x3(lot1=100720)
    elif GetTalkListEntryResult() == 2:
        """State 6,15"""
        # talk:30007600:"Now, time for you to leave, I should think."
        # talk:30007601:"Let this intersection of our paths be the last."
        assert t300001600_x30(text1=30007600, mode4=1)
        """State 8"""
        SetEventFlag(16009206, FlagState.On)
    else:
        """State 7"""
        pass
    """State 18"""
    return 0

def t300001600_x50():
    """State 0,1"""
    if GetEventFlag(16002702):
        """State 2,11"""
        assert t300001600_x52()
        """State 21"""
        Label('L0')
        call = t300001600_x53()
        assert call.Done() or call.Done()
    elif not GetEventFlag(16009215):
        """State 3,12"""
        # talk:30000700:"Did you read the letter left for you?"
        # talk:30000701:"That is the task the Volcano Manor desires you enact."
        # talk:30000702:"You will be compensated once the deed is done. Good luck."
        # talk:30000703:"If you are loath to hunt your own kin, so be it."
        # talk:30000704:"But you must leave this house at once."
        # talk:30000705:"This is a war against the Erdtree."
        # talk:30000706:"We have no place for the meek, nor the luxury of keeping clean hands."
        assert t300001600_x30(text1=30000700, mode4=1)
        """State 8"""
        SetEventFlag(16009215, FlagState.On)
        Goto('L0')
    elif not GetEventFlag(16009216) and GetEventFlagValue(16009260, 3) > 1:
        """State 6,13"""
        # talk:30001000:"You've completed your task."
        # talk:30001001:"I am pleased. Now you are a recusant true, and a full-fledged member of the Volcano Manor."
        # talk:30001002:"This is your reward, as promised."
        assert t300001600_x30(text1=30001000, mode4=1)
        """State 9"""
        SetEventFlag(16009216, FlagState.On)
        """State 14"""
        # lot:100760:Magma Shot
        assert t300001600_x3(lot1=100760)
        """State 15"""
        # talk:30001005:"Never forget. That the recusant fights to tread the path of the champion."
        # talk:30001006:"The way is tainted, but for this very reason,"
        # talk:30001007:"it is the true path to valour."
        assert t300001600_x30(text1=30001005, mode4=1)
        Goto('L0')
    elif not GetEventFlag(16009217) and GetEventFlagValue(16009260, 3) > 2:
        """State 7,16"""
        # talk:30001200:"I see you've performed another task for us."
        # talk:30001201:"Here is your usual reward. Please, take it."
        assert t300001600_x30(text1=30001200, mode4=1)
        """State 10"""
        SetEventFlag(16009217, FlagState.On)
        """State 17"""
        # lot:100770:Serpentbone Blade
        assert t300001600_x3(lot1=100770)
        """State 18"""
        # talk:30001205:"Now, perhaps the time has come to tell you."
        # talk:30001206:"Of the true ruler of this manor, Lord Rykard."
        # talk:30001207:"The Erdtree blessed the Tarnished with grace."
        # talk:30001208:"But it was all too meagre, in the face of the enormity of their task."
        # talk:30001209:"The Tarnished were forced to scavenge, squabbling for crumbs."
        # talk:30001210:"Like the shardbearers, vying for power in the wake of the Shattering."
        # talk:30001211:"Our Lord, indignant, has refused. To scurry about, fighting over what miserly scraps they allow us."
        # talk:30001212:"If the Erdtree, and indeed the very gods, would debase us so,"
        # talk:30001213:"then we are willing to raise the banner of resistance, even if it means heresy."
        # talk:30001214:"We at the Volcano Manor, under Lord Rykard, have sworn no rest until it is done."
        # talk:30001215:"If you follow this heroic path, one day the Lord will see you."
        # talk:30001216:"The Lord's visits with our champions are always a spectacle."
        # talk:30001217:"It cannot come a day too soon!"
        assert t300001600_x30(text1=30001205, mode4=1)
        Goto('L0')
    elif GetEventFlag(16009221) and not GetEventFlag(16009222):
        """State 4,20"""
        assert t300001600_x54()
    else:
        """State 5,19"""
        assert t300001600_x51()
        Goto('L0')
    """State 22"""
    return 0

def t300001600_x51():
    """State 0,1"""
    if GetEventFlagValue(16009260, 3) > 0 and not GetEventFlagValue(16009260, 3) > 1:
        """State 2,5"""
        # talk:30001300:"The letter describes the task the Volcano Manor desires you enact."
        # talk:30001301:"You will be compensated once the deed is done. Good luck."
        assert t300001600_x30(text1=30001300, mode4=1)
    elif GetEventFlagValue(16009260, 3) > 1 and not GetEventFlagValue(16009260, 3) > 2:
        """State 3,6"""
        # talk:30008200:"Now you are a recusant true, and a full-fledged member of the Volcano Manor."
        # talk:30008201:"I am pleased to have you on our side."
        assert t300001600_x30(text1=30008200, mode4=1)
    else:
        """State 4,7"""
        # talk:30001400:"If you follow this heroic path, one day the Lord will see you."
        # talk:30001401:"It cannot come a day too soon!"
        assert t300001600_x30(text1=30001400, mode4=1)
    """State 8"""
    return 0

def t300001600_x52():
    """State 0,1"""
    if not GetEventFlag(16009220):
        """State 2,8"""
        # talk:30011100:"Please, be kind to her. Look after young Zorayas."
        # talk:30011101:"Her true visage belies the purity of her heart."
        assert t300001600_x30(text1=30011100, mode4=1)
    elif not GetEventFlag(16009221):
        """State 3,9"""
        # talk:30011200:"Zorayas has placed her trust in you. All the more reason I must tell you."
        # talk:30011201:"That some things are better left unknown. Besides, no-one should be blamed for their heritage."
        assert t300001600_x30(text1=30011200, mode4=1)
    elif not GetEventFlag(16009223) and not GetEventFlag(16009224) and not GetEventFlag(16009222):
        """State 7,13"""
        assert t300001600_x54()
    elif not GetEventFlag(16009223) and not GetEventFlag(16009224) and GetEventFlag(16009222):
        """State 4,10"""
        # talk:30011300:"My wish is a grave disrespect to her."
        # talk:30011301:"But I've no choice... It must be done."
        assert t300001600_x30(text1=30011300, mode4=1)
    elif GetEventFlag(16009327) and not GetEventFlag(3423):
        """State 5,11"""
        # talk:30011400:"Sweet Zorayas, have I earned your scorn?"
        assert t300001600_x30(text1=30011400, mode4=1)
    else:
        """State 6,12"""
        # talk:30002900:"Please, allow me some time alone."
        assert t300001600_x30(text1=30002900, mode4=1)
    """State 14"""
    return 0

def t300001600_x53():
    """State 0,1"""
    if not GetEventFlag(16009219) and GetEventFlag(16009306):
        """State 2,8"""
        # action:23001007:"Zorayas's form"
        # talk:30011000:"Did you see her?"
        # talk:30011001:"The girl, Rya…with her true face."
        # talk:30011002:"..."
        # talk:30011003:"Well, if she confided in you the name Zorayas,"
        # talk:30011004:"then perhaps it is not my place to speak."
        # talk:30011005:"But as her adoptive mother, I ask of you."
        # talk:30011006:"Please, be kind to her. Look after young Zorayas."
        # talk:30011007:"Her true visage belies the purity of her heart."
        # talk:30011008:"…Honestly, I hardly deserve the sweet child."
        assert t300001600_x55(action1=23001007, text1=30011000, flag1=16009219)
    elif not GetEventFlag(16009220) and GetEventFlag(16009315):
        """State 3,9"""
        # action:23001008:"Zorayas's troubles"
        # talk:30002100:"She said that, to you?"
        # talk:30002101:"I should have known something was wrong. The signs were clear enough."
        # talk:30002102:"Well. Zorayas has placed her trust in you. All the more reason I must tell you."
        # talk:30002103:"That some things are better left unknown. Besides, no-one should be blamed for their heritage."
        # talk:30002104:"Think about it. We are resisting the ways of the Erdtree itself."
        # talk:30002105:"What matters one's lineage in such a crisis?"
        assert t300001600_x55(action1=23001008, text1=30002100, flag1=16009220)
    elif not GetEventFlag(16009221) and GetEventFlag(3429):
        """State 4,10"""
        # action:23001009:"Zorayas's absence"
        # talk:30002200:"No, I haven't seen Zorayas anywhere."
        # talk:30002201:"And she has no scouting duties now."
        # talk:30002202:"Has she gone off in search of answers?"
        # talk:30002203:"Why won't she just listen..."
        assert t300001600_x55(action1=23001009, text1=30002200, flag1=16009221)
    elif not GetEventFlag(16009223) and GetEventFlag(16009327) and not GetEventFlag(3423):
        """State 5,11"""
        # action:23001010:"I gave her the potion"
        # talk:30002500:"Thank you, for allowing me this."
        # talk:30002501:"I will never be a good mother. My heart is too frail."
        # talk:30002502:"Our Lord must have known this all along."
        # talk:30002503:"My meekness is all too clear..."
        assert t300001600_x55(action1=23001010, text1=30002500, flag1=16009223)
    elif not GetEventFlag(16009224) and GetEventFlag(16009222) and GetEventFlag(3423):
        """State 6,12"""
        # action:23001011:"Zorayas is dead"
        # talk:30002600:"Really, she is dead, then..."
        # talk:30002601:"My gratitude for your forthrightness."
        # talk:30002602:"If you would...allow me some time alone."
        assert t300001600_x55(action1=23001011, text1=30002600, flag1=16009224)
    else:
        """State 7"""
        pass
    """State 13"""
    return 0

def t300001600_x54():
    """State 0,3"""
    # talk:30002300:"May I ask your aid?"
    # talk:30002301:"Not as the Manor's proprietress, but as Zorayas' mother."
    # talk:30002302:"If she discovers the answer to her question, and it causes distress,"
    # talk:30002303:"have her drink this potion."
    # talk:30002304:"To purge that which would cause her pain."
    assert t300001600_x30(text1=30002300, mode4=1)
    """State 1"""
    SetEventFlag(16009222, FlagState.On)
    """State 2"""
    SetEventFlag(16002702, FlagState.On)
    """State 4"""
    # lot:100700:Tonic of Forgetfulness
    assert t300001600_x3(lot1=100700)
    """State 5"""
    # talk:30002400:"Yes, I know."
    # talk:30002401:"My wish is a grave disrespect to her."
    # talk:30002402:"No different than the Erdtree's imposition."
    # talk:30002403:"But I've no choice... It must be done."
    assert t300001600_x30(text1=30002400, mode4=1)
    """State 6"""
    return 0

def t300001600_x55(action1=_, text1=_, flag1=_):
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    AddTalkListData(1, action1, -1)
    # action:23001006:"Leave"
    AddTalkListData(2, 23001006, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,9"""
        assert t300001600_x30(text1=text1, mode4=1)
        """State 7"""
        SetEventFlag(16002702, FlagState.On)
        """State 8"""
        SetEventFlag(flag1, FlagState.On)
    else:
        """State 6"""
        pass
    """State 10"""
    return 0

def t300001600_x56():
    """State 0,1"""
    SetEventFlag(16009208, FlagState.On)
    """State 2"""
    return 0

def t300001600_x57(val1=10, z1=12):
    """State 0,7"""
    # actionbutton:6540:"Talk"
    call = t300001600_x0(actionbutton1=6540, flag6=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag5=6000)
    if call.Done():
        """State 9"""
        return 0
    elif GetEventFlag(16009265) and not GetEventFlag(16009258):
        """State 2,4"""
        SetEventFlag(16009258, FlagState.On)
        if GetDistanceToPlayer() < val1:
            """State 5,8"""
            # talk:30080200:"Ahh, my lord..."
            # talk:30080201:"Rykard..."
            assert t300001600_x31(text2=30080200, mode3=1)
        else:
            """State 6"""
            pass
    elif GetEventFlag(16009258):
        """State 3"""
        pass
    """State 1"""
    Quit()

