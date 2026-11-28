# -*- coding: utf-8 -*-
def t412006100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t412006100_x7(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t412006100_1000():
    """State 0,2,3"""
    assert t412006100_x34()
    """State 1"""
    EndMachine(1000)
    Quit()

def t412006100_2000():
    """State 0,2,3"""
    assert t412006100_x35()
    """State 1"""
    EndMachine(2000)
    Quit()

def t412006100_x0(action2=_):
    """State 0,1"""
    OpenGenericDialog(DialogBoxType.CenterBottom2, action2, DialogResult.Leave, DialogBoxStyle.Unk, 2)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    if GetGenericDialogButtonResult() == DialogResult.Left:
        """State 3"""
        return 0
    else:
        """State 4"""
        return 1

def t412006100_x1(actionbutton1=_, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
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
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t412006100_x2():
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

def t412006100_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t412006100_x4(action1=_):
    """State 0,1"""
    OpenGenericDialog(DialogBoxType.CenterBottom1, action1, DialogResult.Left, DialogBoxStyle.OrnateNoOptions, 1)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    return 0

def t412006100_x5(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t412006100_x21()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t412006100_x2()
    else:
        """State 4,7"""
        call = t412006100_x31()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t412006100_x2()
    """State 9"""
    return 0

def t412006100_x6():
    """State 0,1"""
    assert t412006100_x2()
    """State 2"""
    return 0

def t412006100_x7(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t412006100_x24(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t412006100_x23()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t412006100_x8(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t412006100_x11(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t412006100_x15(val1=val1, z1=z1)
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
            call = t412006100_x17(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t412006100_x28() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t412006100_x13(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t412006100_x9(val2=10, val3=12):
    """State 0,1"""
    call = t412006100_x19(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t412006100_x5(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t412006100_x10(flag1=6000, val2=10, val3=12):
    """State 0,8"""
    assert t412006100_x33()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t412006100_x22()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t412006100_x2()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t412006100_x11(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t412006100_x12(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t412006100_x1(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t412006100_x12(machine1=_, val6=_):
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

def t412006100_x13(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t412006100_x2()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t412006100_x14()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t412006100_x29()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t412006100_x14():
    """State 0,1"""
    assert t412006100_x12(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t412006100_x15(val1=5, z1=1):
    """State 0,2"""
    assert t412006100_x25()
    """State 1"""
    call = t412006100_x16()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t412006100_x27()
    """State 4"""
    return 0

def t412006100_x16():
    """State 0,1"""
    assert t412006100_x12(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t412006100_x17(val5=12):
    """State 0,1"""
    call = t412006100_x18()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t412006100_x28()
    """State 3"""
    return 0

def t412006100_x18():
    """State 0,1"""
    assert t412006100_x12(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t412006100_x19(val2=10, val3=12):
    """State 0,5"""
    assert t412006100_x33()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t412006100_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t412006100_x30()
    """Unused"""
    """State 6"""
    return 0

def t412006100_x20():
    """State 0,2"""
    call = t412006100_x12(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t412006100_x21():
    """State 0,1"""
    assert t412006100_x12(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t412006100_x22():
    """State 0,1"""
    assert t412006100_x12(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t412006100_x23():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t412006100_x24(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t412006100_x8(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t412006100_x10(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t412006100_x9(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t412006100_x32() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t412006100_x25():
    """State 0,1"""
    assert t412006100_x26()
    """State 2"""
    return 0

def t412006100_x26():
    """State 0,1"""
    assert t412006100_x12(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t412006100_x27():
    """State 0,1"""
    call = t412006100_x12(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t412006100_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t412006100_x28():
    """State 0,1"""
    call = t412006100_x12(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t412006100_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t412006100_x29():
    """State 0,1"""
    call = t412006100_x12(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t412006100_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t412006100_x30():
    """State 0,1"""
    call = t412006100_x12(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t412006100_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t412006100_x31():
    """State 0,1"""
    assert t412006100_x12(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t412006100_x32():
    """State 0,1"""
    assert t412006100_x2()
    """State 2"""
    return 0

def t412006100_x33():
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

def t412006100_x34():
    """State 0,1"""
    if GetEventFlag(2051459738):
        """State 2,5"""
        assert t412006100_x36()
    elif GetEventFlag(2051459740):
        """State 3,6"""
        assert t412006100_x37()
    elif GetEventFlag(2051459733):
        """State 4,7"""
        # action:24121026:"Puppet of Anna"
        assert t412006100_x4(action1=24121026)
    """State 8"""
    return 0

def t412006100_x35():
    """State 0,1"""
    # actionbutton:206030:"Examine puppet"
    assert (t412006100_x1(actionbutton1=206030, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
            flag4=6000))
    """State 2"""
    return 0

def t412006100_x36():
    """State 0,2"""
    # goods:2219010:Swordhand of Night Jolán +10
    if ComparePlayerInventoryNumber(ItemType.Goods, 2219010, CompareType.Equal, 1, False):
        """State 13,37"""
        # action:24121010:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121010)
        if call.Get() == 0:
            """State 14,16"""
            # goods:2219010:Swordhand of Night Jolán +10
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219010, -1)
            """State 51"""
            assert t412006100_x38()
            """State 52"""
            # lot:107900:Jolán and Anna +10
            assert t412006100_x3(lot1=107900)
            """State 38"""
            Label('L0')
            # action:24121024:"Ushered Anna into Swordhand of Night Jolán's spirit ashes"
            assert t412006100_x4(action1=24121024)
        elif call.Get() == 1:
            """State 15"""
            Label('L1')
    # goods:2219009:Swordhand of Night Jolán +9
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2219009, CompareType.Equal, 1, False):
        """State 12,39"""
        # action:24121009:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121009)
        if call.Get() == 0:
            """State 17,18"""
            # goods:2219009:Swordhand of Night Jolán +9
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219009, -1)
            """State 53"""
            assert t412006100_x38()
            """State 54"""
            # lot:107890:Jolán and Anna +9
            assert t412006100_x3(lot1=107890)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2219008:Swordhand of Night Jolán +8
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2219008, CompareType.Equal, 1, False):
        """State 11,40"""
        # action:24121008:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121008)
        if call.Get() == 0:
            """State 19,20"""
            # goods:2219008:Swordhand of Night Jolán +8
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219008, -1)
            """State 55"""
            assert t412006100_x38()
            """State 56"""
            # lot:107880:Jolán and Anna +8
            assert t412006100_x3(lot1=107880)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2219007:Swordhand of Night Jolán +7
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2219007, CompareType.Equal, 1, False):
        """State 10,41"""
        # action:24121007:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121007)
        if call.Get() == 0:
            """State 21,22"""
            # goods:2219007:Swordhand of Night Jolán +7
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219007, -1)
            """State 57"""
            assert t412006100_x38()
            """State 65"""
            # lot:107870:Jolán and Anna +7
            assert t412006100_x3(lot1=107870)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2219006:Swordhand of Night Jolán +6
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2219006, CompareType.Equal, 1, False):
        """State 9,42"""
        # action:24121006:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121006)
        if call.Get() == 0:
            """State 23,24"""
            # goods:2219006:Swordhand of Night Jolán +6
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219006, -1)
            """State 58"""
            assert t412006100_x38()
            """State 66"""
            # lot:107860:Jolán and Anna +6
            assert t412006100_x3(lot1=107860)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2219005:Swordhand of Night Jolán +5
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2219005, CompareType.Equal, 1, False):
        """State 8,43"""
        # action:24121005:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121005)
        if call.Get() == 0:
            """State 25,26"""
            # goods:2219005:Swordhand of Night Jolán +5
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219005, -1)
            """State 59"""
            assert t412006100_x38()
            """State 67"""
            # lot:107850:Jolán and Anna +5
            assert t412006100_x3(lot1=107850)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2219004:Swordhand of Night Jolán +4
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2219004, CompareType.Equal, 1, False):
        """State 7,44"""
        # action:24121004:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121004)
        if call.Get() == 0:
            """State 27,28"""
            # goods:2219004:Swordhand of Night Jolán +4
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219004, -1)
            """State 60"""
            assert t412006100_x38()
            """State 68"""
            # lot:107840:Jolán and Anna +4
            assert t412006100_x3(lot1=107840)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2219003:Swordhand of Night Jolán +3
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2219003, CompareType.Equal, 1, False):
        """State 6,45"""
        # action:24121003:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121003)
        if call.Get() == 0:
            """State 29,30"""
            # goods:2219003:Swordhand of Night Jolán +3
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219003, -1)
            """State 61"""
            assert t412006100_x38()
            """State 69"""
            # lot:107830:Jolán and Anna +3
            assert t412006100_x3(lot1=107830)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2219002:Swordhand of Night Jolán +2
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2219002, CompareType.Equal, 1, False):
        """State 5,46"""
        # action:24121002:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121002)
        if call.Get() == 0:
            """State 32,31"""
            # goods:2219002:Swordhand of Night Jolán +2
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219002, -1)
            """State 62"""
            assert t412006100_x38()
            """State 70"""
            # lot:107820:Jolán and Anna +2
            assert t412006100_x3(lot1=107820)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2219001:Swordhand of Night Jolán +1
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2219001, CompareType.Equal, 1, False):
        """State 4,47"""
        # action:24121001:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121001)
        if call.Get() == 0:
            """State 33,34"""
            # goods:2219001:Swordhand of Night Jolán +1
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219001, -1)
            """State 63"""
            assert t412006100_x38()
            """State 71"""
            # lot:107810:Jolán and Anna +1
            assert t412006100_x3(lot1=107810)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2219000:Swordhand of Night Jolán
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2219000, CompareType.Equal, 1, False):
        """State 3,48"""
        # action:24121000:"Usher Anna into Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121000)
        if call.Get() == 0:
            """State 35,36"""
            # goods:2219000:Swordhand of Night Jolán
            PlayerEquipmentQuantityChange(ItemType.Goods, 2219000, -1)
            """State 64"""
            assert t412006100_x38()
            """State 50"""
            # lot:107800:Jolán and Anna
            assert t412006100_x3(lot1=107800)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    else:
        """State 1,49"""
        # action:24121022:"Swordhand of Night Jolán's spirit ashes not in inventory"
        assert t412006100_x4(action1=24121022)
    """State 72"""
    return 0

def t412006100_x37():
    """State 0,2"""
    # goods:2220010:Jolán and Anna +10
    if ComparePlayerInventoryNumber(ItemType.Goods, 2220010, CompareType.Equal, 1, False):
        """State 13,37"""
        # action:24121021:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121021)
        if call.Get() == 0:
            """State 14,16"""
            # goods:2220010:Jolán and Anna +10
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220010, -1)
            """State 50"""
            assert t412006100_x39()
            """State 51"""
            # lot:107700:Swordhand of Night Jolán +10
            assert t412006100_x3(lot1=107700)
            """State 38"""
            Label('L0')
            # action:24121025:"Removed Anna from Swordhand of Night Jolán's spirit ashes"
            assert t412006100_x4(action1=24121025)
        elif call.Get() == 1:
            """State 15"""
            Label('L1')
    # goods:2220009:Jolán and Anna +9
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2220009, CompareType.Equal, 1, False):
        """State 12,39"""
        # action:24121020:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121020)
        if call.Get() == 0:
            """State 17,18"""
            # goods:2220009:Jolán and Anna +9
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220009, -1)
            """State 52"""
            assert t412006100_x39()
            """State 53"""
            # lot:107690:Swordhand of Night Jolán +9
            assert t412006100_x3(lot1=107690)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2220008:Jolán and Anna +8
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2220008, CompareType.Equal, 1, False):
        """State 11,40"""
        # action:24121019:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121019)
        if call.Get() == 0:
            """State 19,20"""
            # goods:2220008:Jolán and Anna +8
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220008, -1)
            """State 54"""
            assert t412006100_x39()
            """State 55"""
            # lot:107680:Swordhand of Night Jolán +8
            assert t412006100_x3(lot1=107680)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2220007:Jolán and Anna +7
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2220007, CompareType.Equal, 1, False):
        """State 10,41"""
        # action:24121018:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121018)
        if call.Get() == 0:
            """State 21,22"""
            # goods:2220007:Jolán and Anna +7
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220007, -1)
            """State 56"""
            assert t412006100_x39()
            """State 57"""
            # lot:107670:Swordhand of Night Jolán +7
            assert t412006100_x3(lot1=107670)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2220006:Jolán and Anna +6
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2220006, CompareType.Equal, 1, False):
        """State 9,42"""
        # action:24121017:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121017)
        if call.Get() == 0:
            """State 23,24"""
            # goods:2220006:Jolán and Anna +6
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220006, -1)
            """State 58"""
            assert t412006100_x39()
            """State 59"""
            # lot:107660:Swordhand of Night Jolán +6
            assert t412006100_x3(lot1=107660)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2220005:Jolán and Anna +5
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2220005, CompareType.Equal, 1, False):
        """State 8,43"""
        # action:24121016:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121016)
        if call.Get() == 0:
            """State 25,26"""
            # goods:2220005:Jolán and Anna +5
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220005, -1)
            """State 60"""
            assert t412006100_x39()
            """State 61"""
            # lot:107650:Swordhand of Night Jolán +5
            assert t412006100_x3(lot1=107650)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2220004:Jolán and Anna +4
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2220004, CompareType.Equal, 1, False):
        """State 7,44"""
        # action:24121015:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121015)
        if call.Get() == 0:
            """State 27,28"""
            # goods:2220004:Jolán and Anna +4
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220004, -1)
            """State 62"""
            assert t412006100_x39()
            """State 63"""
            # lot:107640:Swordhand of Night Jolán +4
            assert t412006100_x3(lot1=107640)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2220003:Jolán and Anna +3
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2220003, CompareType.Equal, 1, False):
        """State 6,45"""
        # action:24121014:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121014)
        if call.Get() == 0:
            """State 29,30"""
            # goods:2220003:Jolán and Anna +3
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220003, -1)
            """State 64"""
            assert t412006100_x39()
            """State 65"""
            # lot:107630:Swordhand of Night Jolán +3
            assert t412006100_x3(lot1=107630)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2220002:Jolán and Anna +2
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2220002, CompareType.Equal, 1, False):
        """State 5,46"""
        # action:24121013:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121013)
        if call.Get() == 0:
            """State 32,31"""
            # goods:2220002:Jolán and Anna +2
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220002, -1)
            """State 66"""
            assert t412006100_x39()
            """State 67"""
            # lot:107620:Swordhand of Night Jolán +2
            assert t412006100_x3(lot1=107620)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2220001:Jolán and Anna +1
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2220001, CompareType.Equal, 1, False):
        """State 4,47"""
        # action:24121012:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121012)
        if call.Get() == 0:
            """State 33,34"""
            # goods:2220001:Jolán and Anna +1
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220001, -1)
            """State 68"""
            assert t412006100_x39()
            """State 69"""
            # lot:107610:Swordhand of Night Jolán +1
            assert t412006100_x3(lot1=107610)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    # goods:2220000:Jolán and Anna
    elif ComparePlayerInventoryNumber(ItemType.Goods, 2220000, CompareType.Equal, 1, False):
        """State 3,48"""
        # action:24121011:"Remove Anna from Swordhand of Night Jolán's spirit ashes?"
        call = t412006100_x0(action2=24121011)
        if call.Get() == 0:
            """State 35,36"""
            # goods:2220000:Jolán and Anna
            PlayerEquipmentQuantityChange(ItemType.Goods, 2220000, -1)
            """State 70"""
            assert t412006100_x39()
            """State 71"""
            # lot:107600:Swordhand of Night Jolán
            assert t412006100_x3(lot1=107600)
            Goto('L0')
        elif call.Get() == 1:
            Goto('L1')
    else:
        """State 1,49"""
        # action:24121023:"Neither Anna's nor Jolán's spirit ashes are in inventory"
        assert t412006100_x4(action1=24121023)
    """State 72"""
    return 0

def t412006100_x38():
    """State 0,1"""
    SetEventFlag(2051459738, FlagState.Off)
    """State 2"""
    SetEventFlag(2051459740, FlagState.On)
    """State 3"""
    SetEventFlag(2051459739, FlagState.Off)
    """State 4"""
    return 0

def t412006100_x39():
    """State 0,1"""
    SetEventFlag(2051459738, FlagState.On)
    """State 2"""
    SetEventFlag(2051459740, FlagState.Off)
    """State 3"""
    return 0

