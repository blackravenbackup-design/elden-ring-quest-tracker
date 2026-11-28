# -*- coding: utf-8 -*-
def t304001000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t304001000_x6(flag1=3243, flag2=3241, flag3=3242, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=10009301, flag7=10009302, flag8=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1)
    Quit()

def t304001000_1000():
    """State 0,2,3"""
    assert t304001000_x40()
    """State 1"""
    EndMachine(1000)
    Quit()

def t304001000_1001():
    """State 0,2,3"""
    assert t304001000_x49()
    """State 1"""
    EndMachine(1001)
    Quit()

def t304001000_1100():
    """State 0,2,3"""
    assert t304001000_x39()
    """State 1"""
    EndMachine(1100)
    Quit()

def t304001000_1101():
    """State 0,2,3"""
    assert t304001000_x46()
    """State 1"""
    EndMachine(1101)
    Quit()

def t304001000_1102():
    """State 0,2,3"""
    t304001000_x47()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t304001000_1103():
    """State 0,2,3"""
    t304001000_x48()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1103)
    Quit()

def t304001000_x0(actionbutton1=6000, flag5=6001, flag12=6000, flag13=6000, flag14=6000, flag15=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag5) or GetEventFlag(flag12) or GetEventFlag(flag13) or GetEventFlag(flag14) or
                GetEventFlag(flag15))
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag12) and not GetEventFlag(flag13)
            and not GetEventFlag(flag14) and not GetEventFlag(flag15))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t304001000_x1():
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

def t304001000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t304001000_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t304001000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t304001000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t304001000_x1()
    else:
        """State 4,7"""
        call = t304001000_x36()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t304001000_x1()
    """State 9"""
    return 0

def t304001000_x5():
    """State 0,1"""
    assert t304001000_x1()
    """State 2"""
    return 0

def t304001000_x6(flag1=3243, flag2=3241, flag3=3242, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=10009301, flag7=10009302, flag8=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t304001000_x23(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t304001000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t304001000_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=10009301,
                  flag7=10009302, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t304001000_x10(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t304001000_x14(val1=val1, z1=z1)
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
            call = t304001000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t304001000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t304001000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t304001000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t304001000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t304001000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t304001000_x9(flag1=3243, val2=10, val3=12):
    """State 0,8"""
    assert t304001000_x38()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t304001000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t304001000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t304001000_x10(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t304001000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t304001000_x0(actionbutton1=actionbutton1, flag5=flag5, flag12=6000, flag13=6000, flag14=6000,
                flag15=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t304001000_x11(machine1=_, val6=_):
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

def t304001000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t304001000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t304001000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t304001000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t304001000_x13():
    """State 0,1"""
    assert t304001000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t304001000_x14(val1=5, z1=1):
    """State 0,2"""
    assert t304001000_x24()
    """State 1"""
    call = t304001000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t304001000_x26()
    """State 4"""
    return 0

def t304001000_x15():
    """State 0,1"""
    assert t304001000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t304001000_x16(val5=12):
    """State 0,1"""
    call = t304001000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t304001000_x27()
    """State 3"""
    return 0

def t304001000_x17():
    """State 0,1"""
    assert t304001000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t304001000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t304001000_x38()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t304001000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t304001000_x29()
    """Unused"""
    """State 6"""
    return 0

def t304001000_x19():
    """State 0,2"""
    call = t304001000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t304001000_x20():
    """State 0,1"""
    assert t304001000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t304001000_x21():
    """State 0,1"""
    assert t304001000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t304001000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t304001000_x23(flag1=3243, flag2=3241, flag3=3242, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=10009301, flag7=10009302, flag8=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t304001000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t304001000_x9(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t304001000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t304001000_x37() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t304001000_x24():
    """State 0,1"""
    assert t304001000_x25()
    """State 2"""
    return 0

def t304001000_x25():
    """State 0,1"""
    assert t304001000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t304001000_x26():
    """State 0,1"""
    call = t304001000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t304001000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t304001000_x27():
    """State 0,1"""
    call = t304001000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t304001000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t304001000_x28():
    """State 0,1"""
    call = t304001000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t304001000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t304001000_x29():
    """State 0,1"""
    call = t304001000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t304001000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t304001000_x30(text5=_, flag11=10009303, mode7=1):
    """State 0,5"""
    assert t304001000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag11, FlagState.On)
    """State 1"""
    TalkToPlayer(text5, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode7 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t304001000_x31(text4=30400500, flag10=10009304, mode6=1):
    """State 0,5"""
    assert t304001000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag10, FlagState.On)
    """State 6"""
    return 0

def t304001000_x32(text3=_, mode5=1):
    """State 0,4"""
    assert t304001000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t304001000_x33(text2=_, flag9=10002720, mode4=1):
    """State 0,5"""
    assert t304001000_x35() and CheckSpecificPersonTalkHasEnded(0)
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

def t304001000_x34(text1=_, mode3=1):
    """State 0,4"""
    assert t304001000_x35() and CheckSpecificPersonTalkHasEnded(0)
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

def t304001000_x35():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t304001000_x36():
    """State 0,1"""
    assert t304001000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t304001000_x37():
    """State 0,1"""
    assert t304001000_x1()
    """State 2"""
    return 0

def t304001000_x38():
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

def t304001000_x39():
    """State 0,1"""
    if not GetEventFlag(10009303):
        """State 8"""
        assert t304001000_x34(text1=30400100, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
        """State 6"""
        ClearTalkListData()
        """State 7"""
        AddTalkListData(1, 23040001, -1)
        AddTalkListData(2, 23040000, -1)
        """State 2"""
        OpenConversationChoicesMenu(0)
        """State 3"""
        if GetTalkListEntryResult() == 1:
            """State 9"""
            assert t304001000_x30(text5=30400300, flag11=10009303, mode7=1)
        elif GetTalkListEntryResult() == 2:
            """State 10"""
            assert t304001000_x30(text5=30400200, flag11=10009303, mode7=1)
    else:
        """State 5"""
        pass
    """State 4"""
    SetEventFlag(10009302, FlagState.On)
    """State 11"""
    return 0

def t304001000_x40():
    """State 0,1"""
    if not GetEventFlag(10009304):
        """State 3"""
        assert t304001000_x41()
    elif not GetEventFlag(10009305):
        """State 5"""
        assert t304001000_x42()
    elif GetEventFlag(10009335) and not GetEventFlag(10009336) and not GetEventFlag(10009308):
        """State 4"""
        assert t304001000_x43()
    elif not GetEventFlag(10009306):
        """State 6"""
        assert t304001000_x44()
    else:
        """State 7"""
        assert t304001000_x45()
    """State 8"""
    return 0
    """Unused"""
    """State 2"""
    Quit()

def t304001000_x41():
    """State 0,5"""
    assert t304001000_x32(text3=30400400, mode5=1)
    """State 4"""
    ClearTalkListData()
    """State 3"""
    AddTalkListData(1, 23040002, -1)
    """State 1"""
    OpenConversationChoicesMenu(0)
    """State 2"""
    assert GetTalkListEntryResult() == 1
    """State 6"""
    assert t304001000_x31(text4=30400500, flag10=10009304, mode6=1)
    """State 7"""
    return 0

def t304001000_x42():
    """State 0,8"""
    assert t304001000_x32(text3=30400600, mode5=1)
    """State 4"""
    ClearTalkListData()
    """State 3"""
    AddTalkListData(1, 23040003, -1)
    AddTalkListData(2, 23040004, -1)
    """State 1"""
    OpenConversationChoicesMenu(0)
    """State 2"""
    if GetTalkListEntryResult() == 1:
        """State 9"""
        assert t304001000_x32(text3=30400700, mode5=1)
        """State 7"""
        assert t304001000_x3(lot1=100210)
        """State 5"""
        SetEventFlag(10009306, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 10"""
        assert t304001000_x32(text3=30400800, mode5=1)
    """State 6"""
    SetEventFlag(10009305, FlagState.On)
    """State 11"""
    return 0

def t304001000_x43():
    """State 0,7"""
    SetEventFlag(10009308, FlagState.On)
    """State 8"""
    assert t304001000_x32(text3=30401200, mode5=1)
    """State 5"""
    ClearTalkListData()
    """State 4"""
    AddTalkListData(1, 23040005, -1)
    AddTalkListData(2, 23040006, -1)
    """State 2"""
    OpenConversationChoicesMenu(0)
    """State 3"""
    if GetTalkListEntryResult() == 1:
        """State 9"""
        assert t304001000_x32(text3=30401300, mode5=1)
        """State 1"""
        PlayerEquipmentQuantityChange(ItemType.Goods, 8100, -1)
        """State 11"""
        # lot:100200:Neutralizing Boluses
        assert t304001000_x3(lot1=100200)
        """State 6"""
        SetEventFlag(10009336, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 10"""
        assert t304001000_x32(text3=30401400, mode5=1)
    """State 12"""
    return 0

def t304001000_x44():
    """State 0,6"""
    SetEventFlag(10009308, FlagState.Off)
    """State 7"""
    assert t304001000_x32(text3=30400900, mode5=1)
    """State 4"""
    ClearTalkListData()
    """State 3"""
    AddTalkListData(1, 23040007, -1)
    AddTalkListData(2, 23040008, -1)
    """State 1"""
    OpenConversationChoicesMenu(0)
    """State 2"""
    if GetTalkListEntryResult() == 1:
        """State 8"""
        assert t304001000_x32(text3=30401000, mode5=1)
        """State 9"""
        assert t304001000_x3(lot1=60210)
        """State 5"""
        SetEventFlag(10009306, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 10"""
        assert t304001000_x32(text3=30401100, mode5=1)
    """State 11"""
    return 0

def t304001000_x45():
    """State 0,1"""
    SetEventFlag(10009308, FlagState.Off)
    """State 2"""
    if not GetEventFlag(10009307):
        """State 3"""
        assert t304001000_x32(text3=30401600, mode5=1)
    else:
        """State 4"""
        assert t304001000_x32(text3=30401500, mode5=1)
    """State 5"""
    return 0

def t304001000_x46():
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        """State 2"""
        call = t304001000_x34(text1=30401910, mode3=1)
        if call.Done():
            break
        elif IsAttackedBySomeone():
            pass
    """State 3"""
    return 0

def t304001000_x47():
    """State 0,2"""
    if not GetEventFlag(10002720):
        """State 1"""
        if not GetEventFlag(10009348):
            """State 4"""
            SetEventFlag(10009348, FlagState.On)
            """State 5"""
            assert t304001000_x33(text2=30401700, flag9=10002720, mode4=1)
        else:
            """State 6"""
            assert t304001000_x33(text2=30401800, flag9=10002720, mode4=1)
    else:
        pass
    """State 3"""
    Quit()
    """Unused"""
    """State 7"""
    return 0

def t304001000_x48():
    """State 0,1"""
    assert t304001000_x34(text1=30402000, mode3=1)
    """State 2"""
    return 0

def t304001000_x49():
    """State 0,1"""
    assert t304001000_x34(text1=30402100, mode3=1)
    """State 2"""
    return 0

