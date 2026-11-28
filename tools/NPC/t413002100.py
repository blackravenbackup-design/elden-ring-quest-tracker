# -*- coding: utf-8 -*-
def t413002100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t413002100_x5(flag15=4343, flag16=4341, flag17=4342, val4=5, val5=10, val6=12, val7=10, val8=12, actionbutton2=6000,
                  flag18=6000, flag19=6001, flag20=6000, flag21=6000, flag22=6000, z5=1, z6=1000000, z7=1000000,
                  z8=1000000, mode1=1, mode2=1)
    Quit()

def t413002100_1000():
    """State 0,2,3"""
    assert t413002100_x35()
    """State 1"""
    EndMachine(1000)
    Quit()

def t413002100_2000():
    """State 0,2,3"""
    assert t413002100_x36()
    """State 1"""
    EndMachine(2000)
    Quit()

def t413002100_x0(actionbutton1=_, flag19=6001, flag24=6000, flag25=6000, flag26=6000, flag27=6000, flag1=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag19) or GetEventFlag(flag24) or GetEventFlag(flag25) or GetEventFlag(flag26) or
                GetEventFlag(flag27))
        """State 4"""
        assert not GetEventFlag(flag1)
        """State 2"""
        if (GetEventFlag(flag1) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag19) and not GetEventFlag(flag24) and not GetEventFlag(flag25)
            and not GetEventFlag(flag26) and not GetEventFlag(flag27))):
            pass
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t413002100_x1():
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

def t413002100_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t413002100_x3(val5=10, val6=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val5 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t413002100_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val6 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t413002100_x1()
    else:
        """State 4,7"""
        call = t413002100_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val6 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t413002100_x1()
    """State 9"""
    return 0

def t413002100_x4():
    """State 0,1"""
    assert t413002100_x1()
    """State 2"""
    return 0

def t413002100_x5(flag15=4343, flag16=4341, flag17=4342, val4=5, val5=10, val6=12, val7=10, val8=12, actionbutton2=6000,
                  flag18=6000, flag19=6001, flag20=6000, flag21=6000, flag22=6000, z5=1, z6=1000000, z7=1000000,
                  z8=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t413002100_x22(flag15=flag15, flag16=flag16, flag17=flag17, val4=val4, val5=val5, val6=val6, val7=val7,
                              val8=val8, actionbutton2=actionbutton2, flag18=flag18, flag19=flag19, flag20=flag20,
                              flag21=flag21, flag22=flag22, z5=z5, z6=z6, z7=z7, z8=z8, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t413002100_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t413002100_x6(val4=5, val5=10, val6=12, val7=10, val8=12, actionbutton2=6000, flag18=6000, flag19=6001, flag20=6000,
                  flag21=6000, flag22=6000, z5=1, z6=1000000, z7=1000000, z8=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t413002100_x9(actionbutton2=actionbutton2, flag18=flag18, flag19=flag19, z6=z6, z7=z7, z8=z8)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t413002100_x13(val4=val4, z5=z5)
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
        elif GetEventFlag(flag22):
            Goto('L0')
        elif GetEventFlag(flag20) and not GetEventFlag(flag21) and GetDistanceToPlayer() < val7:
            """State 5"""
            call = t413002100_x15(val8=val8)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val8 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t413002100_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t413002100_x11(val5=val5, val6=val6)
    """Unused"""
    """State 7"""
    return 0

def t413002100_x7(val5=10, val6=12):
    """State 0,1"""
    call = t413002100_x17(val5=val5, val6=val6)
    assert IsPlayerDead()
    """State 2"""
    t413002100_x3(val5=val5, val6=val6)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t413002100_x8(flag15=4343, val5=10, val6=12):
    """State 0,8"""
    assert t413002100_x34()
    """State 1"""
    if GetEventFlag(flag15):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val5:
            """State 4,6"""
            call = t413002100_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val6 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t413002100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t413002100_x9(actionbutton2=6000, flag18=6000, flag19=6001, z6=1000000, z7=1000000, z8=1000000):
    """State 0,1"""
    call = t413002100_x10(machine1=2000, val9=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t413002100_x0(actionbutton1=actionbutton2, flag19=flag19, flag24=6000, flag25=6000, flag26=6000,
                flag27=6000, flag1=flag18))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t413002100_x10(machine1=_, val9=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val9
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t413002100_x11(val5=10, val6=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t413002100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val5:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t413002100_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val6 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t413002100_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t413002100_x12():
    """State 0,1"""
    assert t413002100_x10(machine1=1101, val9=1101)
    """State 2"""
    return 0

def t413002100_x13(val4=5, z5=1):
    """State 0,2"""
    assert t413002100_x23()
    """State 1"""
    call = t413002100_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t413002100_x25()
    """State 4"""
    return 0

def t413002100_x14():
    """State 0,1"""
    assert t413002100_x10(machine1=1000, val9=1000)
    """State 2"""
    return 0

def t413002100_x15(val8=12):
    """State 0,1"""
    call = t413002100_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val8 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t413002100_x26()
    """State 3"""
    return 0

def t413002100_x16():
    """State 0,1"""
    assert t413002100_x10(machine1=1100, val9=1100)
    """State 2"""
    return 0

def t413002100_x17(val5=10, val6=12):
    """State 0,5"""
    assert t413002100_x34()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val5
        """State 3"""
        call = t413002100_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val6 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t413002100_x28()
    """Unused"""
    """State 6"""
    return 0

def t413002100_x18():
    """State 0,2"""
    call = t413002100_x10(machine1=1102, val9=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t413002100_x19():
    """State 0,1"""
    assert t413002100_x10(machine1=1001, val9=1001)
    """State 2"""
    return 0

def t413002100_x20():
    """State 0,1"""
    assert t413002100_x10(machine1=1103, val9=1103)
    """State 2"""
    return 0

def t413002100_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t413002100_x22(flag15=4343, flag16=4341, flag17=4342, val4=5, val5=10, val6=12, val7=10, val8=12, actionbutton2=6000,
                   flag18=6000, flag19=6001, flag20=6000, flag21=6000, flag22=6000, z5=1, z6=1000000, z7=1000000,
                   z8=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t413002100_x6(val4=val4, val5=val5, val6=val6, val7=val7, val8=val8, actionbutton2=actionbutton2,
                             flag18=flag18, flag19=flag19, flag20=flag20, flag21=flag21, flag22=flag22, z5=z5,
                             z6=z6, z7=z7, z8=z8, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag15):
            """State 3"""
            Label('L0')
            call = t413002100_x8(flag15=flag15, val5=val5, val6=val6)
            if not CheckSelfDeath() and not GetEventFlag(flag15):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag16) or GetEventFlag(flag17):
            """State 2"""
            call = t413002100_x7(val5=val5, val6=val6)
            if CheckSelfDeath() or GetEventFlag(flag15):
                Goto('L0')
            elif not GetEventFlag(flag16) and not GetEventFlag(flag17):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t413002100_x33() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t413002100_x23():
    """State 0,1"""
    assert t413002100_x24()
    """State 2"""
    return 0

def t413002100_x24():
    """State 0,1"""
    assert t413002100_x10(machine1=1104, val9=1104)
    """State 2"""
    return 0

def t413002100_x25():
    """State 0,1"""
    call = t413002100_x10(machine1=1201, val9=1201)
    if call.Get() == 1:
        """State 2"""
        assert t413002100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t413002100_x26():
    """State 0,1"""
    call = t413002100_x10(machine1=1300, val9=1300)
    if call.Get() == 1:
        """State 2"""
        assert t413002100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t413002100_x27():
    """State 0,1"""
    call = t413002100_x10(machine1=1301, val9=1301)
    if call.Get() == 1:
        """State 2"""
        assert t413002100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t413002100_x28():
    """State 0,1"""
    call = t413002100_x10(machine1=1302, val9=1302)
    if call.Get() == 1:
        """State 2"""
        assert t413002100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t413002100_x29(text3=113031000, flag23=21009209, mode4=1):
    """State 0,5"""
    assert t413002100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:113031000:"Queen Marika, I implore thee, bestow thy grace."
    # talk:113031001:"Take not from me my solitary light..."
    TalkToPlayer(text3, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag23, FlagState.On)
    """State 6"""
    return 0

def t413002100_x30(text1=_, mode3=1):
    """State 0,4"""
    assert t413002100_x31() and CheckSpecificPersonTalkHasEnded(0)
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

def t413002100_x31():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t413002100_x32():
    """State 0,1"""
    assert t413002100_x10(machine1=1002, val9=1002)
    """State 2"""
    return 0

def t413002100_x33():
    """State 0,1"""
    assert t413002100_x1()
    """State 2"""
    return 0

def t413002100_x34():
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

def t413002100_x35():
    """State 0,1"""
    if GetEventFlag(4346):
        """State 2,5"""
        # talk:113031000:"Queen Marika, I implore thee, bestow thy grace."
        # talk:113031001:"Take not from me my solitary light..."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t413002100_x29(text3=113031000, flag23=21009209, mode4=1)
        """State 4"""
        # goods:2002120:Iris of Grace
        # goods:2002130:Iris of Occultation
        assert t413002100_x37(z1=21000710, goods1=2002120, goods2=2002130)
    else:
        """State 3"""
        pass
    """State 6"""
    return 0

def t413002100_x36():
    """State 0,3"""
    if GetEventFlag(4346):
        """State 4,2"""
        if not GetEventFlag(21009212):
            """State 6,8"""
            # actionbutton:206000:"Talk"
            # talk:113030000:"Queen Marika, mother to us all."
            # talk:113030001:"Favour me with thy grace."
            # talk:113030002:"I have met many who would threaten or\ndistress thee, and quelled each and all."
            # talk:113030003:"And I hereby swear to never cease."
            # talk:113030004:"So, please, grant me thy grace."
            # talk:113030005:"Leave me with my solitary light..."
            call = t413002100_x45(actionbutton1=206000, flag1=6000, text1=113030000, flag2=21009208, flag3=21002702,
                                  flag4=21002705)
            def WhilePaused():
                GiveSpEffectToSelf(9625)
            if call.Done():
                Goto('L0')
            elif GetEventFlag(21009212):
                pass
        else:
            pass
        """State 7,1"""
        Quit()
    else:
        """State 5"""
        pass
    """State 9"""
    Label('L0')
    return 0

def t413002100_x37(z1=21000710, goods1=2002120, goods2=2002130):
    """State 0,7"""
    SetEventFlag(21009223, FlagState.Off)
    """State 6"""
    SetEventFlag(21009210, FlagState.Off)
    SetEventFlag(21009211, FlagState.Off)
    """State 8"""
    # goods:2002120:Iris of Grace
    # goods:2002130:Iris of Occultation
    if (ComparePlayerInventoryNumber(ItemType.Goods, goods1, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        goods2, CompareType.GreaterOrEqual, 1, False)):
        """State 9,11"""
        # action:24130000:"Use Iris of Grace"
        # action:24130001:"Use Iris of Occultation"
        # action:24130002:"Leave"
        call = t413002100_x38(action1=24130000, action2=24130001, action3=24130002, goods1=goods1, goods2=goods2)
        if call.Get() == 0:
            """State 1,4"""
            SetEventFlag(21009210, FlagState.On)
            """State 12"""
            # talk:113040000:"Ahh!"
            # talk:113040001:"Queen Marika. Dearest mother!"
            # talk:113040002:"I shall silence all who would trespass upon thy peace."
            # talk:113040003:"As decreed by the Grace of Gold."
            # talk:113040004:"Ahhh! No soul shall thy sanctity imperil!"
            # goods:2002120:Iris of Grace
            assert (t413002100_x44(flag5=21009223, flag6=21002710, flag7=21002713, flag8=21009220, flag9=21009221,
                    flag10=21009222, z1=z1, flag11=21002711, flag12=21002714, val1=4, flag13=21009206, text2=113040000,
                    val2=7, z2=21009223, flag14=21009214, val3=40, z3=90305, goods3=2002120, z4=21009212))
        elif call.Get() == 1:
            """State 2,5"""
            SetEventFlag(21009211, FlagState.On)
            """State 13"""
            # talk:113050000:"Ahh, ahh..."
            # talk:113050001:"I would not. Am I not pure? Defile thee, I would never."
            # talk:113050002:"I ask, why wouldst thou think to purloin from me?"
            # talk:113050003:"Deignest thou not to look upon me?"
            # talk:113050004:"All this time, I held in my heart only thee!"
            # goods:2002130:Iris of Occultation
            assert (t413002100_x44(flag5=21009223, flag6=21002710, flag7=21002713, flag8=21009220, flag9=21009221,
                    flag10=21009222, z1=z1, flag11=21002711, flag12=21002714, val1=4, flag13=21009207, text2=113050000,
                    val2=7, z2=21009223, flag14=21009214, val3=40, z3=90310, goods3=2002130, z4=21009212))
        elif call.Done():
            """State 3"""
            pass
    else:
        """State 10"""
        pass
    """State 14"""
    return 0

def t413002100_x38(action1=24130000, action2=24130001, action3=24130002, goods1=2002120, goods2=2002130):
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # goods:2002120:Iris of Grace
    # action:24130000:"Use Iris of Grace"
    AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, goods1, CompareType.GreaterOrEqual, 1, False),
                      1, action1, -1)
    # goods:2002130:Iris of Occultation
    # action:24130001:"Use Iris of Occultation"
    AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, goods2, CompareType.GreaterOrEqual, 1, False),
                      2, action2, -1)
    # action:24130002:"Leave"
    AddTalkListData(3, action3, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,9"""
        return 0
    elif GetTalkListEntryResult() == 2:
        """State 6,10"""
        return 1
    elif GetTalkListEntryResult() == 3:
        """State 8,11"""
        return 2
    else:
        """State 7,12"""
        return 3

def t413002100_x39(z1=21000710):
    """State 0"""
    while True:
        """State 1"""
        def WhilePaused():
            TurnCharacterToFaceEntity(90011, 10000, z1, -1)
        assert GetCurrentStateElapsedFrames() > 1
    """Unused"""
    """State 2"""
    return 0

def t413002100_x40(flag10=21009222):
    """State 0"""
    while True:
        """State 5,3"""
        if GetRelativeAngleBetweenSelfAndPlayer() < 40:
            """State 1,4"""
            SetEventFlag(flag10, FlagState.On)
        else:
            """State 2,6"""
            SetEventFlag(flag10, FlagState.Off)
    """Unused"""
    """State 7"""
    return 0

def t413002100_x41(flag8=21009220, flag9=21009221, flag10=21009222, z1=21000710):
    """State 0"""
    while True:
        """State 2"""
        if GetEventFlag(flag8):
            """State 8,11"""
            call = t413002100_x40(flag10=flag10)
            if call.Done():
                pass
            elif not GetEventFlag(flag8):
                break
        elif GetEventFlag(flag10):
            """State 9"""
            break
    """State 3,4"""
    if not GetEventFlag(flag10):
        """State 6"""
        while True:
            """State 1"""
            assert GetEventFlag(flag9)
            """State 10"""
            call = t413002100_x39(z1=z1)
            if call.Done():
                pass
            elif not GetEventFlag(flag9):
                break
        """State 7"""
    else:
        """State 5"""
        pass
    """State 12"""
    return 0

def t413002100_x42(flag11=21002711, flag12=21002714, val1=4, val2=7, flag5=21009223):
    """State 0,1"""
    assert GetEventFlag(flag11) and GetEventFlag(flag12)
    """State 4"""
    SetEventFlag(flag5, FlagState.On)
    """State 2"""
    assert GetCurrentStateElapsedTime() > val1
    """State 3"""
    assert GetCurrentStateElapsedTime() > val2
    """State 5"""
    return 0

def t413002100_x43(text2=_, flag13=_, flag14=21009214, val3=40, z4=21009212):
    """State 0,7"""
    assert t413002100_x30(text1=text2, mode3=1)
    """State 4"""
    if CheckSpecificPersonTalkHasEnded(0):
        """State 5"""
        pass
    elif GetDistanceToPlayer() > val3:
        """State 3,6"""
        assert t413002100_x31()
    """State 2"""
    SetEventFlag(flag13, FlagState.On)
    """State 1"""
    SetEventFlag(flag14, FlagState.On)
    """State 8"""
    return 0

def t413002100_x44(flag5=21009223, flag6=21002710, flag7=21002713, flag8=21009220, flag9=21009221, flag10=21009222,
                   z1=21000710, flag11=21002711, flag12=21002714, val1=4, flag13=_, text2=_, val2=7, z2=21009223,
                   flag14=21009214, val3=40, z3=_, goods3=_, z4=21009212):
    """State 0,3"""
    if not GetEventFlag(flag5):
        """State 6,11"""
        SetEventFlag(flag6, FlagState.On)
        SetEventFlag(flag7, FlagState.On)
        call = t413002100_x41(flag8=flag8, flag9=flag9, flag10=flag10, z1=z1)
        if call.Done():
            """State 12"""
            call = t413002100_x42(flag11=flag11, flag12=flag12, val1=val1, val2=val2, flag5=flag5)
            def ExitPause():
                SetEventFlag(flag6, FlagState.Off)
                SetEventFlag(flag7, FlagState.Off)
            if call.Done():
                pass
            elif not GetEventFlag(flag6) or not GetEventFlag(flag7):
                """State 4"""
                pass
        elif not GetEventFlag(flag6) or not GetEventFlag(flag7):
            """State 1"""
            pass
        """State 5"""
        if GetEventFlag(flag5):
            """State 10"""
            SetEventFlag(21009240, FlagState.On)
            """State 9"""
            PlayerEquipmentQuantityChange(ItemType.Goods, goods3, -1)
            """State 2"""
            Label('L0')
            """State 13"""
            def WhilePaused():
                RequestAnimation(z3, -1)
                GiveSpEffectToSelf(9625)
            assert t413002100_x43(text2=text2, flag13=flag13, flag14=flag14, val3=val3, z4=z4)
        else:
            """State 8"""
            pass
    else:
        """State 7"""
        Goto('L0')
    """State 14"""
    return 0

def t413002100_x45(actionbutton1=206000, flag1=6000, text1=113030000, flag2=21009208, flag3=21002702, flag4=21002705):
    """State 0,1"""
    if GetEventFlag(flag2):
        """State 3,9"""
        assert (t413002100_x0(actionbutton1=actionbutton1, flag19=6001, flag24=6000, flag25=6000, flag26=6000,
                flag27=6000, flag1=flag1))
    else:
        """State 2"""
        while True:
            """State 10"""
            call = t413002100_x0(actionbutton1=actionbutton1, flag19=6001, flag24=6000, flag25=6000, flag26=6000,
                                 flag27=6000, flag1=flag1)
            if call.Done():
                break
            elif not GetEventFlag(flag3) and not GetEventFlag(flag2) and GetEventFlag(flag4):
                """State 4,5,6"""
                SetEventFlag(flag3, FlagState.On)
                """State 7"""
                SetEventFlag(flag2, FlagState.On)
                """State 11"""
                call = t413002100_x30(text1=text1, mode3=1)
                if call.Done() and CheckSpecificPersonTalkHasEnded(0):
                    pass
                elif GetDistanceToPlayer() > 40:
                    """State 8,12"""
                    assert t413002100_x31()
    """State 13"""
    return 0

