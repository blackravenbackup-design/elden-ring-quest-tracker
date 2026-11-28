# -*- coding: utf-8 -*-
def t319201202_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t319201202_x20(flag1=4063, flag2=4061, flag3=4062, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    Quit()

def t319201202_1000():
    """State 0,2,3"""
    assert t319201202_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t319201202_1001():
    """State 0,2,3"""
    assert t319201202_x1()
    """State 1"""
    EndMachine(1001)
    Quit()

def t319201202_1101():
    """State 0,2,3"""
    assert t319201202_x2()
    """State 1"""
    EndMachine(1101)
    Quit()

def t319201202_1102():
    """State 0,2,3"""
    t319201202_x3()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t319201202_1103():
    """State 0,2,3"""
    assert t319201202_x4()
    """State 1"""
    EndMachine(1103)
    Quit()

def t319201202_2000():
    """State 0,2,3"""
    assert t319201202_x5(z5=10, z6=12)
    """State 1"""
    EndMachine(2000)
    Quit()

def t319201202_x0():
    """State 0,1"""
    if GetEventFlag(4065):
        """State 3"""
        assert t319201202_x6()
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t319201202_x1():
    """State 0,1"""
    # talk:31981200:"You defiled cretin. My brother is now avenged!"
    t319201202_x47(text1=31981200, mode3=1)
    Quit()
    """Unused"""
    """State 2"""
    return 0

def t319201202_x2():
    """State 0,1,2,3,4"""
    return 0

def t319201202_x3():
    """State 0,2,3,4"""
    # talk:31903300:"Soon you will know... Vengeance for Darian."
    # talk:31903301:"The wrath of D..."
    assert t319201202_x7(text2=31903300, flag9=12029001)
    """State 1"""
    Quit()
    """Unused"""
    """State 5"""
    return 0

def t319201202_x4():
    """State 0,1"""
    # talk:31981300:"How could this..."
    # talk:31981301:"Forgive me, Darian... D-Darian..."
    t319201202_x47(text1=31981300, mode3=1)
    Quit()
    """Unused"""
    """State 2"""
    return 0

def t319201202_x5(z5=10, z6=12):
    """State 0,2"""
    if GetEventFlag(4065):
        """State 3,5"""
        assert t319201202_x8(z7=10, z8=12)
    else:
        """State 1,4"""
        # actionbutton:6000:"Talk"
        assert (t319201202_x15(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                flag4=6000))
    """State 6"""
    return 0

def t319201202_x6():
    """State 0,3"""
    if GetEventFlag(4043):
        """State 2"""
        if GetEventFlag(12029016):
            """State 1,5"""
            assert t319201202_x10()
        else:
            """State 4"""
            assert t319201202_x9()
    else:
        """State 6"""
        assert t319201202_x11()
    """State 7"""
    return 0

def t319201202_x7(text2=31903300, flag9=12029001):
    """State 0,2"""
    if not GetEventFlag(12029001):
        """State 3,5"""
        assert t319201202_x46(text2=text2, flag9=flag9, mode4=1)
    else:
        """State 4"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 6"""
    return 0

def t319201202_x8(z7=10, z8=12):
    """State 0"""
    while True:
        """State 1"""
        # actionbutton:6000:"Talk"
        call = t319201202_x15(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                              flag4=6000)
        if call.Done():
            break
        # protector:600000:Twinned Helm
        # protector:600100:Twinned Armor
        # protector:600200:Twinned Gauntlets
        # protector:600300:Twinned Greaves
        elif (ComparePlayerInventoryNumber(ItemType.Protector, 600000, CompareType.GreaterOrEqual, 1, False) and
              ComparePlayerInventoryNumber(ItemType.Protector, 600100, CompareType.GreaterOrEqual, 1, False) and
              ComparePlayerInventoryNumber(ItemType.Protector, 600200, CompareType.GreaterOrEqual, 1, False) and
              ComparePlayerInventoryNumber(ItemType.Protector, 600300, CompareType.GreaterOrEqual, 1, False)):
            """State 2"""
            # actionbutton:6480:"Talk"
            call = t319201202_x15(actionbutton1=6480, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                                  flag4=6000)
            if call.Done():
                break
            # protector:600000:Twinned Helm
            # protector:600100:Twinned Armor
            # protector:600200:Twinned Gauntlets
            # protector:600300:Twinned Greaves
            elif (ComparePlayerInventoryNumber(ItemType.Protector, 600000, CompareType.Equal, 0, False) or ComparePlayerInventoryNumber(ItemType.Protector,
                  600100, CompareType.Equal, 0, False) or ComparePlayerInventoryNumber(ItemType.Protector, 600200,
                  CompareType.Equal, 0, False) or ComparePlayerInventoryNumber(ItemType.Protector, 600300, CompareType.Equal,
                  0, False)):
                pass
    """State 3"""
    return 0

def t319201202_x9():
    """State 0,1"""
    # protector:600000:Twinned Helm
    # protector:600100:Twinned Armor
    # protector:601100:Twinned Armor (Altered)
    # protector:600200:Twinned Gauntlets
    # protector:600300:Twinned Greaves
    if (ComparePlayerInventoryNumber(ItemType.Protector, 600000, CompareType.GreaterOrEqual, 1, False) and (ComparePlayerInventoryNumber(ItemType.Protector,
        600100, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Protector, 601100,
        CompareType.GreaterOrEqual, 1, False)) and ComparePlayerInventoryNumber(ItemType.Protector, 600200, CompareType.GreaterOrEqual,
        1, False) and ComparePlayerInventoryNumber(ItemType.Protector, 600300, CompareType.GreaterOrEqual, 1, False)):
        """State 3"""
        SetEventFlag(12029015, FlagState.On)
        """State 6"""
        assert t319201202_x13()
    else:
        """State 4"""
        # talk:31903100:"Ah, aah..."
        # talk:31903101:"D-da...ri..."
        # talk:31903102:"Ngh...nnngh..."
        assert t319201202_x45(text3=31903100, mode5=1)
        """State 2"""
        SetEventFlag(12029015, FlagState.On)
        """State 5"""
        assert t319201202_x12()
    """State 7"""
    return 0

def t319201202_x10():
    """State 0,2"""
    # talk:31903100:"Ah, aah..."
    # talk:31903101:"D-da...ri..."
    # talk:31903102:"Ngh...nnngh..."
    assert t319201202_x45(text3=31903100, mode5=1)
    """State 1"""
    SetEventFlag(12029015, FlagState.On)
    """State 3"""
    assert t319201202_x12()
    """State 4"""
    return 0

def t319201202_x11():
    """State 0,2"""
    # talk:31903000:"<sleeping>"
    assert t319201202_x45(text3=31903000, mode5=1)
    """State 1"""
    SetEventFlag(12029015, FlagState.On)
    """State 3"""
    assert t319201202_x12()
    """State 4"""
    return 0

def t319201202_x12():
    """State 0,2"""
    if not GetEventFlag(60847):
        """State 1"""
        # gesture:105:Inner Order
        AcquireGesture(105)
        """State 3"""
        SetEventFlag(60847, FlagState.On)
    else:
        pass
    """State 4"""
    return 0

def t319201202_x13():
    """State 0,4"""
    # action:23191010:"Hand over the Twinned Armor set?"
    call = t319201202_x14(action1=23191010)
    if call.Get() == 0:
        """State 3"""
        # protector:600100:Twinned Armor
        if ComparePlayerInventoryNumber(ItemType.Protector, 600100, CompareType.GreaterOrEqual, 1, False):
            """State 1"""
            # protector:600000:Twinned Helm
            PlayerEquipmentQuantityChange(ItemType.Protector, 600000, -1)
            # protector:600100:Twinned Armor
            PlayerEquipmentQuantityChange(ItemType.Protector, 600100, -1)
            # protector:600200:Twinned Gauntlets
            PlayerEquipmentQuantityChange(ItemType.Protector, 600200, -1)
            # protector:600300:Twinned Greaves
            PlayerEquipmentQuantityChange(ItemType.Protector, 600300, -1)
        else:
            """State 2"""
            # protector:600000:Twinned Helm
            PlayerEquipmentQuantityChange(ItemType.Protector, 600000, -1)
            # protector:601100:Twinned Armor (Altered)
            PlayerEquipmentQuantityChange(ItemType.Protector, 601100, -1)
            # protector:600200:Twinned Gauntlets
            PlayerEquipmentQuantityChange(ItemType.Protector, 600200, -1)
            # protector:600300:Twinned Greaves
            PlayerEquipmentQuantityChange(ItemType.Protector, 600300, -1)
        """State 5"""
        # talk:31903100:"Ah, aah..."
        # talk:31903101:"D-da...ri..."
        # talk:31903102:"Ngh...nnngh..."
        assert t319201202_x44(text4=31903100, flag10=12029016, mode6=1)
        """State 6"""
        assert t319201202_x12()
    elif call.Done():
        pass
    """State 7"""
    return 0

def t319201202_x14(action1=23191010):
    """State 0,1"""
    # action:23191010:"Hand over the Twinned Armor set?"
    OpenGenericDialog(DialogBoxType.CenterBottom2, action1, DialogResult.Leave, DialogBoxStyle.Unk, 2)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    if GetGenericDialogButtonResult() == DialogResult.Left:
        """State 3"""
        return 0
    else:
        """State 4"""
        return 1

def t319201202_x15(actionbutton1=_, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag5) or GetEventFlag(flag11) or GetEventFlag(flag12) or GetEventFlag(flag13) or
                GetEventFlag(flag14))
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag11) and not GetEventFlag(flag12)
            and not GetEventFlag(flag13) and not GetEventFlag(flag14))):
            pass
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t319201202_x16():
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

def t319201202_x17():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t319201202_x18(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t319201202_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t319201202_x16()
    else:
        """State 4,7"""
        call = t319201202_x49()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t319201202_x16()
    """State 9"""
    return 0

def t319201202_x19():
    """State 0,1"""
    assert t319201202_x16()
    """State 2"""
    return 0

def t319201202_x20(flag1=4063, flag2=4061, flag3=4062, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t319201202_x37(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t319201202_x36()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t319201202_x21(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t319201202_x24(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t319201202_x28(val1=val1, z1=z1)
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
            call = t319201202_x30(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t319201202_x41() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t319201202_x26(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t319201202_x22(val2=10, val3=12):
    """State 0,1"""
    call = t319201202_x32(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t319201202_x18(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t319201202_x23(flag1=4063, val2=10, val3=12):
    """State 0,8"""
    assert t319201202_x51()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t319201202_x35()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t319201202_x16()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t319201202_x24(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t319201202_x25(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t319201202_x15(actionbutton1=actionbutton1, flag5=flag5, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t319201202_x25(machine1=_, val6=_):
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

def t319201202_x26(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t319201202_x16()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t319201202_x27()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t319201202_x42()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t319201202_x27():
    """State 0,1"""
    assert t319201202_x25(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t319201202_x28(val1=5, z1=1):
    """State 0,2"""
    assert t319201202_x38()
    """State 1"""
    call = t319201202_x29()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t319201202_x40()
    """State 4"""
    return 0

def t319201202_x29():
    """State 0,1"""
    assert t319201202_x25(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t319201202_x30(val5=12):
    """State 0,1"""
    call = t319201202_x31()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t319201202_x41()
    """State 3"""
    return 0

def t319201202_x31():
    """State 0,1"""
    assert t319201202_x25(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t319201202_x32(val2=10, val3=12):
    """State 0,5"""
    assert t319201202_x51()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t319201202_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t319201202_x43()
    """Unused"""
    """State 6"""
    return 0

def t319201202_x33():
    """State 0,2"""
    call = t319201202_x25(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t319201202_x34():
    """State 0,1"""
    assert t319201202_x25(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t319201202_x35():
    """State 0,1"""
    assert t319201202_x25(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t319201202_x36():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t319201202_x37(flag1=4063, flag2=4061, flag3=4062, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t319201202_x21(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t319201202_x23(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t319201202_x22(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t319201202_x50() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t319201202_x38():
    """State 0,1"""
    assert t319201202_x39()
    """State 2"""
    return 0

def t319201202_x39():
    """State 0,1"""
    assert t319201202_x25(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t319201202_x40():
    """State 0,1"""
    call = t319201202_x25(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t319201202_x19()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t319201202_x41():
    """State 0,1"""
    call = t319201202_x25(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t319201202_x19()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t319201202_x42():
    """State 0,1"""
    call = t319201202_x25(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t319201202_x19()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t319201202_x43():
    """State 0,1"""
    call = t319201202_x25(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t319201202_x19()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t319201202_x44(text4=31903100, flag10=12029016, mode6=1):
    """State 0,5"""
    assert t319201202_x17() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag10, FlagState.On)
    """State 1"""
    # talk:31903100:"Ah, aah..."
    # talk:31903101:"D-da...ri..."
    # talk:31903102:"Ngh...nnngh..."
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t319201202_x45(text3=_, mode5=1):
    """State 0,4"""
    assert t319201202_x17() and CheckSpecificPersonTalkHasEnded(0)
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

def t319201202_x46(text2=31903300, flag9=12029001, mode4=1):
    """State 0,5"""
    assert t319201202_x48() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 1"""
    # talk:31903300:"Soon you will know... Vengeance for Darian."
    # talk:31903301:"The wrath of D..."
    TalkToPlayer(text2, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t319201202_x47(text1=_, mode3=1):
    """State 0,4"""
    assert t319201202_x48() and CheckSpecificPersonTalkHasEnded(0)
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

def t319201202_x48():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t319201202_x49():
    """State 0,1"""
    assert t319201202_x25(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t319201202_x50():
    """State 0,1"""
    assert t319201202_x16()
    """State 2"""
    return 0

def t319201202_x51():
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

