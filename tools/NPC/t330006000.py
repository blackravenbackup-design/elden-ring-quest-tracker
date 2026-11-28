# -*- coding: utf-8 -*-
def t330006000_1():
    """State 0,1"""
    # actionbutton:6240:"Talk"
    t330006000_x5(flag6=3723, flag7=3721, flag8=3722, val9=12, val10=10, val11=12, val12=10, val13=12, actionbutton1=6240,
                  flag9=6000, flag10=6001, flag11=6000, flag12=6000, flag13=6000, z4=1, z5=1000000, z6=1000000,
                  z7=1000000, mode2=1, mode3=1)
    Quit()

def t330006000_1000():
    """State 0,2,3"""
    assert t330006000_x40()
    """State 1"""
    EndMachine(1000)
    Quit()

def t330006000_1101():
    """State 0,2,3"""
    assert t330006000_x41(flag1=1037462710, flag2=1037462711, flag3=1037462712, flag4=1037462713, flag5=1037462714)
    """State 1"""
    EndMachine(1101)
    Quit()

def t330006000_1103():
    """State 0,2,3"""
    assert t330006000_x42()
    """State 1"""
    EndMachine(1103)
    Quit()

def t330006000_2000():
    """State 0,2,3"""
    assert t330006000_x43()
    """State 1"""
    EndMachine(2000)
    Quit()

def t330006000_x0(actionbutton1=6240, flag10=6001, flag15=6000, flag16=6000, flag17=6000, flag18=6000, flag9=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag10) or GetEventFlag(flag15) or GetEventFlag(flag16) or GetEventFlag(flag17) or
                GetEventFlag(flag18))
        """State 4"""
        assert not GetEventFlag(flag9)
        """State 2"""
        if (GetEventFlag(flag9) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag10) and not GetEventFlag(flag15) and not GetEventFlag(flag16)
            and not GetEventFlag(flag17) and not GetEventFlag(flag18))):
            pass
        # actionbutton:6240:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t330006000_x1():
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

def t330006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t330006000_x3(val10=10, val11=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val10 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t330006000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val11 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t330006000_x1()
    else:
        """State 4,7"""
        call = t330006000_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val11 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t330006000_x1()
    """State 9"""
    return 0

def t330006000_x4():
    """State 0,1"""
    assert t330006000_x1()
    """State 2"""
    return 0

def t330006000_x5(flag6=3723, flag7=3721, flag8=3722, val9=12, val10=10, val11=12, val12=10, val13=12, actionbutton1=6240,
                  flag9=6000, flag10=6001, flag11=6000, flag12=6000, flag13=6000, z4=1, z5=1000000, z6=1000000,
                  z7=1000000, mode2=1, mode3=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t330006000_x22(flag6=flag6, flag7=flag7, flag8=flag8, val9=val9, val10=val10, val11=val11, val12=val12,
                              val13=val13, actionbutton1=actionbutton1, flag9=flag9, flag10=flag10, flag11=flag11,
                              flag12=flag12, flag13=flag13, z4=z4, z5=z5, z6=z6, z7=z7, mode2=mode2, mode3=mode3)
        assert IsClientPlayer()
        """State 1"""
        call = t330006000_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t330006000_x6(val9=12, val10=10, val11=12, val12=10, val13=12, actionbutton1=6240, flag9=6000, flag10=6001,
                  flag11=6000, flag12=6000, flag13=6000, z4=1, z5=1000000, z6=1000000, z7=1000000, mode2=1, mode3=1):
    """State 0"""
    while True:
        """State 2"""
        call = t330006000_x9(actionbutton1=actionbutton1, flag9=flag9, flag10=flag10, z5=z5, z6=z6, z7=z7)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t330006000_x13(val9=val9, z4=z4)
            def WhilePaused():
                ChangeCameraIf(GetDistanceToPlayer() > 2.5, -1)
                RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
                GiveSpEffectToPlayer(9640)
                SetLookAtEntityForTalkIf(mode2 == 1, -1, 0)
                SetLookAtEntityForTalkIf(mode3 == 1, 0, -1)
            def ExitPause():
                ChangeCamera(-1)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif IsAttackedBySomeone() and not DoesSelfHaveSpEffect(9626) and not DoesSelfHaveSpEffect(9627):
            pass
        elif GetEventFlag(flag13):
            Goto('L0')
        elif GetEventFlag(flag11) and not GetEventFlag(flag12) and GetDistanceToPlayer() < val12:
            """State 5"""
            call = t330006000_x15(val13=val13)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val13 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t330006000_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t330006000_x11(val10=val10, val11=val11)
    """Unused"""
    """State 7"""
    return 0

def t330006000_x7(val10=10, val11=12):
    """State 0,1"""
    call = t330006000_x17(val10=val10, val11=val11)
    assert IsPlayerDead()
    """State 2"""
    t330006000_x3(val10=val10, val11=val11)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t330006000_x8(flag6=3723, val10=10, val11=12):
    """State 0,8"""
    assert t330006000_x39()
    """State 1"""
    if GetEventFlag(flag6):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val10:
            """State 4,6"""
            call = t330006000_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val11 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t330006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t330006000_x9(actionbutton1=6240, flag9=6000, flag10=6001, z5=1000000, z6=1000000, z7=1000000):
    """State 0,1"""
    call = t330006000_x10(machine1=2000, val16=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t330006000_x0(actionbutton1=actionbutton1, flag10=flag10, flag15=6000, flag16=6000, flag17=6000,
                flag18=6000, flag9=flag9))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t330006000_x10(machine1=_, val16=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val16
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t330006000_x11(val10=10, val11=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t330006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val10:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t330006000_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val11 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t330006000_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t330006000_x12():
    """State 0,1"""
    assert t330006000_x10(machine1=1101, val16=1101)
    """State 2"""
    return 0

def t330006000_x13(val9=12, z4=1):
    """State 0,2"""
    assert t330006000_x23()
    """State 1"""
    call = t330006000_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val9 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t330006000_x25()
    """State 4"""
    return 0

def t330006000_x14():
    """State 0,1"""
    assert t330006000_x10(machine1=1000, val16=1000)
    """State 2"""
    return 0

def t330006000_x15(val13=12):
    """State 0,1"""
    call = t330006000_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val13 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t330006000_x26()
    """State 3"""
    return 0

def t330006000_x16():
    """State 0,1"""
    assert t330006000_x10(machine1=1100, val16=1100)
    """State 2"""
    return 0

def t330006000_x17(val10=10, val11=12):
    """State 0,5"""
    assert t330006000_x39()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val10
        """State 3"""
        call = t330006000_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val11 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t330006000_x28()
    """Unused"""
    """State 6"""
    return 0

def t330006000_x18():
    """State 0,2"""
    call = t330006000_x10(machine1=1102, val16=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t330006000_x19():
    """State 0,1"""
    assert t330006000_x10(machine1=1001, val16=1001)
    """State 2"""
    return 0

def t330006000_x20():
    """State 0,1"""
    assert t330006000_x10(machine1=1103, val16=1103)
    """State 2"""
    return 0

def t330006000_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t330006000_x22(flag6=3723, flag7=3721, flag8=3722, val9=12, val10=10, val11=12, val12=10, val13=12, actionbutton1=6240,
                   flag9=6000, flag10=6001, flag11=6000, flag12=6000, flag13=6000, z4=1, z5=1000000, z6=1000000,
                   z7=1000000, mode2=1, mode3=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t330006000_x6(val9=val9, val10=val10, val11=val11, val12=val12, val13=val13, actionbutton1=actionbutton1,
                             flag9=flag9, flag10=flag10, flag11=flag11, flag12=flag12, flag13=flag13, z4=z4, z5=z5,
                             z6=z6, z7=z7, mode2=mode2, mode3=mode3)
        if CheckSelfDeath() or GetEventFlag(flag6):
            """State 3"""
            Label('L0')
            call = t330006000_x8(flag6=flag6, val10=val10, val11=val11)
            if not CheckSelfDeath() and not GetEventFlag(flag6):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag7) or GetEventFlag(flag8):
            """State 2"""
            call = t330006000_x7(val10=val10, val11=val11)
            if CheckSelfDeath() or GetEventFlag(flag6):
                Goto('L0')
            elif not GetEventFlag(flag7) and not GetEventFlag(flag8):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t330006000_x38() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t330006000_x23():
    """State 0,1"""
    assert t330006000_x24()
    """State 2"""
    return 0

def t330006000_x24():
    """State 0,1"""
    assert t330006000_x10(machine1=1104, val16=1104)
    """State 2"""
    return 0

def t330006000_x25():
    """State 0,1"""
    call = t330006000_x10(machine1=1201, val16=1201)
    if call.Get() == 1:
        """State 2"""
        assert t330006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t330006000_x26():
    """State 0,1"""
    call = t330006000_x10(machine1=1300, val16=1300)
    if call.Get() == 1:
        """State 2"""
        assert t330006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t330006000_x27():
    """State 0,1"""
    call = t330006000_x10(machine1=1301, val16=1301)
    if call.Get() == 1:
        """State 2"""
        assert t330006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t330006000_x28():
    """State 0,1"""
    call = t330006000_x10(machine1=1302, val16=1302)
    if call.Get() == 1:
        """State 2"""
        assert t330006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t330006000_x29(text4=_, flag14=_, mode7=1):
    """State 0,5"""
    assert t330006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode7 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag14, FlagState.On)
    """State 6"""
    return 0

def t330006000_x30(text1=_, mode6=1):
    """State 0,4"""
    assert t330006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode6 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t330006000_x31(text3=_, flag1=_, mode5=1):
    """State 0,5"""
    assert t330006000_x33() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 1)
    """State 4"""
    if mode5 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t330006000_x32(text2=33080500, mode4=1):
    """State 0,4"""
    assert t330006000_x33() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:33080500:"Aaa...aaargh!"
    TalkToPlayer(text2, -1, -1, 1)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t330006000_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t330006000_x34():
    """State 0,1"""
    assert t330006000_x10(machine1=1002, val16=1002)
    """State 2"""
    return 0

def t330006000_x35(val1=_, val2=_, val5=_, z2=0):
    """State 0,1"""
    SetWorkValue(z2, 0)
    while True:
        """State 2"""
        if (ComparePlayerInventoryNumber(ItemType.Goods, val1 + GetWorkValue(z2), CompareType.GreaterOrEqual, 1,
            False) and not GetEventFlag(val5 + GetWorkValue(z2))):
            """State 4"""
            return 1
        elif GetWorkValue(z2) > val2 - val1:
            break
        else:
            """Pass"""
            SetWorkValue(z2, GetWorkValue(z2) + 1)
    """State 3"""
    return 0

def t330006000_x36(val15=_, val7=_, val1=_, val2=_, val5=_, z8=0):
    """State 0,1"""
    SetWorkValue(z8, 0)
    while True:
        """State 2"""
        AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, val1 + GetWorkValue(z8), CompareType.GreaterOrEqual, 1, False) and not GetEventFlag(val5 + GetWorkValue(z8)),
                          val15 + GetWorkValue(z8), val7 + GetWorkValue(z8), -1)
        if GetWorkValue(z8) > val2 - val1:
            break
        else:
            """Pass"""
            SetWorkValue(z8, GetWorkValue(z8) + 1)
    """State 3,4"""
    return 0

def t330006000_x37(val14=_, val1=_, val5=_, text1=33010000):
    """State 0,1"""
    PlayerEquipmentQuantityChange(ItemType.Goods, val1 + GetTalkListEntryResult() - val14, -1)
    """State 2"""
    SetEventFlag(val5 + GetTalkListEntryResult() - val14, FlagState.On)
    """State 3"""
    assert t330006000_x30(text1=text1, mode6=1)
    """State 4"""
    return 0

def t330006000_x38():
    """State 0,1"""
    assert t330006000_x1()
    """State 2"""
    return 0

def t330006000_x39():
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

def t330006000_x40():
    """State 0,1"""
    if GetEventFlag(3725):
        """State 3"""
        def WhilePaused():
            RequestAnimation(20009, -1)
        assert t330006000_x44()
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t330006000_x41(flag1=1037462710, flag2=1037462711, flag3=1037462712, flag4=1037462713, flag5=1037462714):
    """State 0,1"""
    SetEventFlag(1037462715, FlagState.On)
    if not GetEventFlag(flag1):
        """State 3"""
        # talk:33080000:"Mngh!"
        assert t330006000_x31(text3=33080000, flag1=flag1, mode5=1)
    elif not GetEventFlag(flag2):
        """State 4"""
        # talk:33080100:"Stop it, please."
        # talk:33080101:"My flesh is akin to stone."
        assert t330006000_x31(text3=33080100, flag1=flag2, mode5=1)
    elif not GetEventFlag(flag3):
        """State 5"""
        # talk:33080200:"I cannot be wounded. I cannot die."
        # talk:33080201:"But nor will I cause any harm unto you."
        # talk:33080202:"Cease your futile efforts."
        assert t330006000_x31(text3=33080200, flag1=flag3, mode5=1)
    elif not GetEventFlag(flag4) and GetSelfHP() < 66:
        """State 6"""
        # talk:33080300:"Well, aren't we determined."
        # talk:33080301:"..."
        assert t330006000_x31(text3=33080300, flag1=flag4, mode5=1)
    elif not GetEventFlag(flag5) and GetSelfHP() < 33:
        """State 7"""
        # talk:33080400:"..."
        assert t330006000_x31(text3=33080400, flag1=flag5, mode5=1)
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t330006000_x42():
    """State 0,1"""
    # talk:33080500:"Aaa...aaargh!"
    assert t330006000_x32(text2=33080500, mode4=1)
    """State 2"""
    return 0

def t330006000_x43():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6240:"Talk"
        call = t330006000_x0(actionbutton1=6240, flag10=6001, flag15=6000, flag16=6000, flag17=6000, flag18=6000,
                             flag9=6000)
        if call.Done():
            break
        elif DoesSelfHaveSpEffect(11436):
            """State 1"""
            assert not DoesSelfHaveSpEffect(11436)
    """State 3"""
    return 0

def t330006000_x44():
    """State 0,1"""
    if GetEventFlag(1037469256):
        """State 2"""
        if GetEventFlag(1037462715):
            """State 4"""
            assert t330006000_x46()
        else:
            """State 5"""
            assert t330006000_x47()
    else:
        """State 3"""
        assert t330006000_x45()
    """State 6"""
    return 0

def t330006000_x45():
    """State 0,1"""
    if GetEventFlag(1037462715):
        """State 3"""
        # talk:33002100:"Are you quite finished?"
        # talk:33002101:"I suppose my ample frame must have given you quite the fright."
        # talk:33002102:"Allow me to introduce myself. Miriel, steward of this sacred chamber."
        # talk:33002103:"My apologies, for the unseemly state of affairs."
        # talk:33002104:"Do you know the origin of this place?"
        # talk:33002105:"How it came to be known as the Church of Vows?"
        assert t330006000_x30(text1=33002100, mode6=1)
        """State 5"""
        assert t330006000_x48(mode1=1)
    else:
        """State 2"""
        # talk:33000100:"You're Tarnished, aren't you?"
        # talk:33000101:"I welcome you, to the Church of Vows."
        # talk:33000102:"I am Miriel, steward of this sacred chamber."
        # talk:33000103:"My apologies, for the unseemly state of affairs."
        # talk:33000104:"Do you know the origin of this place?"
        # talk:33000105:"How it came to be known as the Church of Vows?"
        assert t330006000_x30(text1=33000100, mode6=1)
        """State 4"""
        assert t330006000_x48(mode1=0)
    """State 6"""
    return 0

def t330006000_x46():
    """State 0,1"""
    if not GetEventFlag(1037469259):
        """State 5"""
        # talk:33002000:"Are you quite finished?"
        # talk:33002001:"Take this opportunity to learn to master your emotions."
        # talk:33002002:"Worry not, I take no offence. But others are not always so forgiving."
        # talk:33002003:"Some take to anger, others sorrow... Bonds are fragile things, wont to break under strain."
        # talk:33002004:"And once they're broken, everything is lost, with naught to gain."
        assert t330006000_x29(text4=33002000, flag14=1037469259, mode7=1)
    else:
        """State 4"""
        # talk:33002200:"Are you quite finished, now?"
        assert t330006000_x30(text1=33002200, mode6=1)
    """State 3"""
    SetEventFlag(1037462715, FlagState.Off)
    """State 2"""
    SetEventFlag(1037462719, FlagState.On)
    """State 6"""
    return 0

def t330006000_x47():
    """State 0,3"""
    if not GetEventFlag(1037469257):
        """State 8"""
        # talk:33000300:"Oh, was there something you needed?"
        # talk:33000301:"You are free to show yourself around."
        # talk:33000302:"I would serve as your guide, only my legs aren't what they used to be..."
        # talk:33000303:"If you find anything of use, you are free to take it with you."
        # talk:33000304:"Unless perhaps you are in search of instruction?"
        # talk:33000305:"In which case, I will share all that I know."
        assert t330006000_x29(text4=33000300, flag14=1037469257, mode7=1)
        """State 1"""
        Label('L0')
        SetEventFlag(1037462719, FlagState.On)
    else:
        """State 2"""
        if not GetEventFlag(1037462719):
            """State 6"""
            # talk:33001000:"Greetings. Do you need anything?"
            assert t330006000_x30(text1=33001000, mode6=1)
            """State 4"""
            SetEventFlag(1037460701, FlagState.On)
            Goto('L0')
        else:
            """State 7"""
            # talk:33000400:"Is there something else?"
            assert t330006000_x30(text1=33000400, mode6=1)
    """State 5"""
    assert t330006000_x49(z1=0, val1=8850, val2=8854, val3=8855, val4=8865, val5=1037469300, val6=1037469305)
    """State 9"""
    return 0

def t330006000_x48(mode1=_):
    """State 0,1"""
    ClearPreviousMenuSelection()
    """State 2"""
    ClearTalkListData()
    """State 3"""
    # action:23301000:"I don't know"
    AddTalkListData(1, 23301000, -1)
    """State 4"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 5"""
    if GetTalkListEntryResult() == 1:
        """State 9"""
        # talk:33000200:"Well, that is a shame. But who can blame you?"
        # talk:33000201:"The Shattering has caused us - all of us - to lose sight of something very dear."
        # talk:33000202:"It is here, at the Church of Vows, that the great houses of the Erdtree and the Moon were joined."
        # talk:33000203:"By the matrimonial bond between red-haired Radagon and Rennala of the Full Moon."
        # talk:33000204:"And so, our church holds in view the monuments of both houses."
        # talk:33000205:"The Erdtree of the Capital, and the Academy of Raya Lucaria."
        assert t330006000_x29(text4=33000200, flag14=1037469256, mode7=1)
        """State 8"""
        SetEventFlag(1037462719, FlagState.On)
        if mode1 == 1:
            """State 7"""
            SetEventFlag(1037469259, FlagState.On)
            SetEventFlag(1037462715, FlagState.Off)
        else:
            pass
    else:
        """State 6"""
        pass
    """State 10"""
    return 0

def t330006000_x49(z1=0, val1=8850, val2=8854, val3=8855, val4=8865, val5=1037469300, val6=1037469305):
    """State 0"""
    while Loop('mainloop'):
        """State 1"""
        ClearPreviousMenuSelection()
        while True:
            """State 2"""
            Label('L0')
            ClearTalkListData()
            """State 7"""
            assert t330006000_x50(z1=z1, val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, val6=val6)
            """State 3"""
            ShowShopMessage(TalkOptionsType.Regular)
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 4"""
            if GetTalkListEntryResult() == 1:
                Break('mainloop')
            elif GetTalkListEntryResult() == 2:
                """State 8"""
                assert t330006000_x57()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 3:
                """State 9"""
                assert t330006000_x63()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 4:
                """State 10"""
                assert t330006000_x62()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 5:
                """State 11"""
                assert t330006000_x58()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 6:
                """State 12"""
                assert t330006000_x64()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 7:
                """State 13"""
                assert t330006000_x59()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 8:
                """State 14"""
                assert t330006000_x65()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 9:
                """State 6"""
                OpenRegularShop(100425, 100474)
                assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            elif GetTalkListEntryResult() == 10:
                """State 15"""
                assert t330006000_x60()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 11:
                """State 17"""
                # action:23160026:"Don't give a scroll"
                assert t330006000_x68(z2=0, val1=val1, val2=val2, val5=val5, val7=23160021, action1=23160026)
            elif GetTalkListEntryResult() == 12:
                """State 16"""
                # action:23510022:"Don't give a prayerbook"
                assert t330006000_x67(z3=0, val3=val3, val4=val4, val6=val6, val8=23510011, action2=23510022)
            else:
                """State 18"""
                return 0
    """State 5"""
    OpenRegularShop(100400, 100424)
    assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    Goto('L0')

def t330006000_x50(z1=0, val1=8850, val2=8854, val3=8855, val4=8865, val5=1037469300, val6=1037469305):
    """State 0,1"""
    # action:23300000:"Study sorcery"
    AddTalkListData(1, 23300000, -1)
    # action:23300013:"Study incantations"
    AddTalkListData(9, 23300013, -1)
    """State 4"""
    assert t330006000_x66(z1=z1, val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, val6=val6)
    """State 3"""
    assert t330006000_x51()
    """State 2"""
    # action:20000009:"Leave"
    AddTalkListData(99, 20000009, -1)
    """State 5"""
    return 0

def t330006000_x51():
    """State 0,1"""
    assert t330006000_x52()
    """State 2"""
    assert t330006000_x53()
    """State 3"""
    assert t330006000_x54()
    """State 4"""
    return 0

def t330006000_x52():
    """State 0,1"""
    SetEventFlag(1037469270, FlagState.Off)
    SetEventFlag(1037469260, FlagState.Off)
    SetEventFlag(1037469262, FlagState.Off)
    SetEventFlag(1037469271, FlagState.Off)
    SetEventFlag(1037469272, FlagState.Off)
    SetEventFlag(1037469273, FlagState.Off)
    SetEventFlag(1037469274, FlagState.Off)
    SetEventFlag(1037469275, FlagState.Off)
    """State 5"""
    assert t330006000_x61()
    """State 2"""
    SetEventFlagIf((GetEventFlag(1037469263) or GetEventFlag(1037469261)) and not GetEventFlag(1037469264), 1037469271,
                   FlagState.On)
    """State 3"""
    assert t330006000_x55()
    """State 4"""
    assert t330006000_x56()
    """State 6"""
    return 0

def t330006000_x53():
    """State 0,1"""
    if GetEventFlag(1037469271):
        """State 3"""
        SetEventFlag(1037469272, FlagState.Off)
        SetEventFlag(1037469274, FlagState.Off)
        SetEventFlag(1037469275, FlagState.Off)
    else:
        """State 4"""
        if GetEventFlag(1037469272):
            """State 6"""
            SetEventFlag(1037469271, FlagState.Off)
            SetEventFlag(1037469274, FlagState.Off)
            SetEventFlag(1037469275, FlagState.Off)
        else:
            """State 2"""
            if GetEventFlag(1037469274):
                """State 7"""
                SetEventFlag(1037469271, FlagState.Off)
                SetEventFlag(1037469272, FlagState.Off)
                SetEventFlag(1037469275, FlagState.Off)
            else:
                """State 5"""
                if GetEventFlag(1037469275):
                    """State 8"""
                    SetEventFlag(1037469271, FlagState.Off)
                    SetEventFlag(1037469272, FlagState.Off)
                    SetEventFlag(1037469274, FlagState.Off)
                else:
                    pass
    """State 9"""
    return 0

def t330006000_x54():
    """State 0,1"""
    # action:23300002:"Show Celestial Dew"
    AddTalkListDataIf(GetEventFlag(1037469270), 2, 23300002, -1)
    # action:23300006:"About absolution"
    AddTalkListDataIf(GetEventFlag(1037469262), 4, 23300006, -1)
    # action:23300003:"Talk"
    AddTalkListDataIf(GetEventFlag(1037469271), 10, 23300003, -1)
    # action:23300007:"About Radagon"
    AddTalkListDataIf(GetEventFlag(1037469272), 5, 23300007, -1)
    # action:23300008:"About Radagon"
    AddTalkListDataIf(GetEventFlag(1037469273) and not GetEventFlag(1037469266), 6, 23300008, -1)
    # action:23300009:"About Rennala"
    AddTalkListDataIf(GetEventFlag(1037469274), 7, 23300009, -1)
    # action:23300010:"About Rennala"
    AddTalkListDataIf(GetEventFlag(1037469275), 8, 23300010, -1)
    # action:23300005:"About the miracle"
    AddTalkListDataIf(GetEventFlag(1037469260), 3, 23300005, -1)
    # action:23300008:"About Radagon"
    AddTalkListDataIf(GetEventFlag(1037469273) and GetEventFlag(1037469266), 6, 23300008, -1)
    """State 2"""
    return 0

def t330006000_x55():
    """State 0,1"""
    if GetEventFlag(1037469265):
        """State 3"""
        if GetEventFlag(1037469266) and GetEventFlag(11009555):
            pass
        else:
            """State 4"""
            SetEventFlag(1037469273, FlagState.On)
    else:
        """State 2"""
        SetEventFlag(1037469272, FlagState.On)
    """State 5"""
    return 0

def t330006000_x56():
    """State 0,1"""
    if GetEventFlag(1037469267):
        """State 2"""
        if GetEventFlag(1037469268):
            pass
        else:
            """State 4"""
            SetEventFlag(1037469275, FlagState.On)
    else:
        """State 3"""
        SetEventFlag(1037469274, FlagState.On)
    """State 5"""
    return 0

def t330006000_x57():
    """State 0,1"""
    # talk:33001100:"Do you possess any celestial dew?"
    # talk:33001101:"Then I would like to share my knowledge with you."
    # talk:33001102:"Concerning the miracle of this Church of Vows."
    # talk:33001103:"Radagon once cleansed himself with celestial dew,"
    # talk:33001104:"repented his territorial aggressions, and swore his love to Rennala."
    # talk:33001105:"The Order of the Erdtree and the fate of the moon were conjoined, and all the wounds of war forgiven."
    # talk:33001106:"This miracle blesses the church to this day."
    # talk:33001107:"And so, you need only follow Radagon's example,"
    # talk:33001108:"to restore any bond, however strained or severed, to its rightful state of harmony."
    assert t330006000_x29(text4=33001100, flag14=1037469263, mode7=1)
    """State 2"""
    return 0

def t330006000_x58():
    """State 0,1"""
    # talk:33005000:"You wish to know more of Lord Radagon?"
    # talk:33005001:"Lord Radagon was a great champion, possessed of flowing red locks."
    # talk:33005002:"He came to these lands at the head of a great golden host, when he met Lady Rennala in battle."
    # talk:33005003:"He soon repented his territorial aggressions though, and became husband to the Carian Queen."
    # talk:33005004:"However. When Godfrey, first Elden Lord, was hounded from the Lands Between,"
    # talk:33005005:"Radagon left Rennala to return to the Erdtree Capital, becoming Queen Marika's second husband and King Consort."
    # talk:33005006:"Taking the title...of second Elden Lord."
    # talk:33005007:"The mystery endures, to this day..."
    # talk:33005008:"As to why Lord Radagon would cast Lady Rennala aside..."
    # talk:33005009:"And moreover...why a mere champion would be chosen for the seat of Elden Lord..."
    assert t330006000_x29(text4=33005000, flag14=1037469265, mode7=1)
    """State 2"""
    return 0

def t330006000_x59():
    """State 0,1"""
    # talk:33005200:"You wish to know more of Lady Rennala?"
    # talk:33005201:"She is Queen, head of the Carian royal family, and governor of the Academy of Raya Lucaria."
    # talk:33005202:"The great and beautiful Full Moon Witch."
    # talk:33005203:"Sadly, her heart was broken when Lord Radagon left her."
    # talk:33005204:"And then, when the academy rebelled against the royals, she was locked away in the grand library."
    assert t330006000_x29(text4=33005200, flag14=1037469267, mode7=1)
    """State 2"""
    return 0

def t330006000_x60():
    """State 0,1"""
    # talk:33001200:"My faith does not waver."
    # talk:33001201:"The miracle rooted in these grounds will, once again, mend the world."
    # talk:33001202:"And this time, its bounty will not be squandered."
    # talk:33001203:"If you would be Elden Lord, Tarnished,"
    # talk:33001204:"I hope that you, too, will share my faith."
    assert t330006000_x29(text4=33001200, flag14=1037469264, mode7=1)
    """State 2"""
    return 0

def t330006000_x61():
    """State 0,1"""
    if GetEventFlag(1037469277):
        """State 3"""
        if GetEventFlag(1037469261):
            pass
        else:
            """State 4"""
            SetEventFlag(1037469262, FlagState.On)
    else:
        """State 5"""
        if GetEventFlag(1037469263):
            """State 6"""
            SetEventFlag(1037469260, FlagState.On)
        else:
            """State 7"""
            # goods:2130:Celestial Dew
            if ComparePlayerInventoryNumber(ItemType.Goods, 2130, CompareType.Greater, 0, False):
                """State 2"""
                SetEventFlag(1037469270, FlagState.On)
            else:
                pass
    """State 8"""
    return 0

def t330006000_x62():
    """State 0,1"""
    # talk:33003300:"Ah, I see you have undergone absolution, the miracle that blossoms from these grounds."
    # talk:33003301:"Good. As such, the bond you may have strained or severed..."
    # talk:33003302:"Has been restored, to its rightful state of harmony."
    # talk:33003303:"Be mindful, not to take for granted..."
    # talk:33003304:"the serenity restored by this miracle."
    # talk:33003305:"And take care. Never to break a bond again."
    assert t330006000_x29(text4=33003300, flag14=1037469261, mode7=1)
    """State 2"""
    return 0

def t330006000_x63():
    """State 0,1"""
    # talk:33003100:"To experience the miracle, kneel in the basin at the back, and cleanse yourself with celestial dew."
    # talk:33003101:"Absolution will be yours. Any bond, no matter how strained, or even severed, will be put to rights."
    assert t330006000_x30(text1=33003100, mode6=1)
    """State 2"""
    return 0

def t330006000_x64():
    """State 0,1"""
    # talk:33005100:"You know, it's said that Lord Radagon harboured a secret..."
    # talk:33005101:"A famed sculptor of the Erdtree Capital was once summoned to render Lord Radagon's likeness in giant stature."
    # talk:33005102:"When he glimpsed the skeleton in Radagon's closet."
    # talk:33005103:"And as such, it's said the great statue harbours his secret too."
    assert t330006000_x29(text4=33005100, flag14=1037469266, mode7=1)
    """State 2"""
    return 0

def t330006000_x65():
    """State 0,1"""
    # talk:33005300:"In the end, Lady Rennala was left alone, cradling the amber egg Lord Radagon bequeathed her."
    # talk:33005301:"Now she devotes herself to it through forbidden rite;"
    # talk:33005302:"the grim art of reincarnation."
    # talk:33005303:"You would do well to remember..."
    # talk:33005304:"Severing a vow, strongest of bonds, has consequences ever more dire."
    assert t330006000_x29(text4=33005300, flag14=1037469268, mode7=1)
    """State 2"""
    return 0

def t330006000_x66(z1=0, val1=8850, val2=8854, val3=8855, val4=8865, val5=1037469300, val6=1037469305):
    """State 0,3"""
    call = t330006000_x35(val1=val1, val2=val2, val5=val5, z2=z1)
    if call.Get() == 1:
        """State 1"""
        Label('L0')
        # action:23300011:"Give a scroll"
        AddTalkListData(11, 23300011, -1)
    elif call.Done():
        """State 5"""
        call = t330006000_x35(val1=8866, val2=8866, val5=1037469316, z2=z1)
        if call.Get() == 1:
            Goto('L0')
        elif call.Done():
            pass
    """State 4"""
    call = t330006000_x35(val1=val3, val2=val4, val5=val6, z2=z1)
    if call.Get() == 1:
        """State 2"""
        # action:23300012:"Give a prayerbook"
        AddTalkListData(12, 23300012, -1)
    elif call.Done():
        pass
    """State 6"""
    return 0

def t330006000_x67(z3=0, val3=8855, val4=8865, val6=1037469305, val8=23510011, action2=23510022):
    """State 0"""
    while True:
        """State 1"""
        ClearTalkListData()
        """State 5"""
        assert t330006000_x36(val15=1, val7=val8, val1=val3, val2=val4, val5=val6, z8=0)
        """State 2"""
        # action:23510022:"Don't give a prayerbook"
        AddTalkListData(99, action2, -1)
        """State 3"""
        ShowShopMessage(TalkOptionsType.Old)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 0 or GetTalkListEntryResult() == 99:
            break
        else:
            """State 6"""
            # talk:33010000:"Oh, what have we here?"
            # talk:33010001:"Very well, let us both learn together."
            # talk:33010002:"Heresy is not native to the world; it is but a contrivance."
            # talk:33010003:"All things can be conjoined."
            assert t330006000_x37(val14=1, val1=val3, val5=val6, text1=33010000)
            """State 7"""
            call = t330006000_x35(val1=val3, val2=val4, val5=val6, z2=z3)
            if call.Get() == 1:
                pass
            elif call.Done():
                break
    """State 8"""
    return 0

def t330006000_x68(z2=0, val1=8850, val2=8854, val5=1037469300, val7=23160021, action1=23160026):
    """State 0"""
    while True:
        """State 1"""
        ClearTalkListData()
        """State 5"""
        assert t330006000_x36(val15=1, val7=val7, val1=val1, val2=val2, val5=val5, z8=0)
        """State 8"""
        assert t330006000_x36(val15=50, val7=23160028, val1=8866, val2=8866, val5=1037469316, z8=0)
        """State 2"""
        # action:23160026:"Don't give a scroll"
        AddTalkListData(99, action1, -1)
        """State 3"""
        ShowShopMessage(TalkOptionsType.Old)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 0 or GetTalkListEntryResult() == 99:
            break
        elif GetTalkListEntryResult() == 50:
            """State 9"""
            # talk:33010000:"Oh, what have we here?"
            # talk:33010001:"Very well, let us both learn together."
            # talk:33010002:"Heresy is not native to the world; it is but a contrivance."
            # talk:33010003:"All things can be conjoined."
            assert t330006000_x37(val14=50, val1=8866, val5=1037469316, text1=33010000)
            """State 7"""
            Label('L0')
            call = t330006000_x35(val1=val1, val2=val2, val5=val5, z2=z2)
            if call.Get() == 1:
                pass
            elif call.Done():
                """State 10"""
                call = t330006000_x35(val1=8866, val2=8866, val5=1037469316, z2=z2)
                if call.Get() == 1:
                    pass
                elif call.Done():
                    break
        else:
            """State 6"""
            # talk:33010000:"Oh, what have we here?"
            # talk:33010001:"Very well, let us both learn together."
            # talk:33010002:"Heresy is not native to the world; it is but a contrivance."
            # talk:33010003:"All things can be conjoined."
            assert t330006000_x37(val14=1, val1=val1, val5=val5, text1=33010000)
            Goto('L0')
    """State 11"""
    return 0

