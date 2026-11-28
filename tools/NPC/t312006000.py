# -*- coding: utf-8 -*-
def t312006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t312006000_x6(flag1=3363, flag2=3361, flag3=3362, val1=5, val2=10, val3=12, val4=70, val5=70, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t312006000_1000():
    """State 0,2,3"""
    assert t312006000_x38()
    """State 1"""
    EndMachine(1000)
    Quit()

def t312006000_1001():
    """State 0,2,3"""
    assert t312006000_x49()
    """State 1"""
    EndMachine(1001)
    Quit()

def t312006000_1101():
    """State 0,2,3"""
    assert t312006000_x39()
    """State 1"""
    EndMachine(1101)
    Quit()

def t312006000_1102():
    """State 0,2,3"""
    t312006000_x40()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t312006000_1103():
    """State 0,2,3"""
    assert t312006000_x41()
    """State 1"""
    EndMachine(1103)
    Quit()

def t312006000_2000():
    """State 0,2,3"""
    assert t312006000_x42()
    """State 1"""
    EndMachine(2000)
    Quit()

def t312006000_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag4=6000):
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
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t312006000_x1():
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

def t312006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t312006000_x3(lot1=104000):
    """State 0,1"""
    # lot:104000:Ancient Dragon Smithing Stone
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t312006000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t312006000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t312006000_x1()
    else:
        """State 4,7"""
        call = t312006000_x35()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t312006000_x1()
    """State 9"""
    return 0

def t312006000_x5():
    """State 0,1"""
    assert t312006000_x1()
    """State 2"""
    return 0

def t312006000_x6(flag1=3363, flag2=3361, flag3=3362, val1=5, val2=10, val3=12, val4=70, val5=70, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t312006000_x23(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t312006000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t312006000_x7(val1=5, val2=10, val3=12, val4=70, val5=70, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t312006000_x10(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t312006000_x14(val1=val1, z1=z1)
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
            call = t312006000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t312006000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t312006000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t312006000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t312006000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t312006000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t312006000_x9(flag1=3363, val2=10, val3=12):
    """State 0,8"""
    assert t312006000_x37()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t312006000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t312006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t312006000_x10(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t312006000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t312006000_x0(actionbutton1=actionbutton1, flag5=flag5, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t312006000_x11(machine1=_, val6=_):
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

def t312006000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t312006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t312006000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t312006000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t312006000_x13():
    """State 0,1"""
    assert t312006000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t312006000_x14(val1=5, z1=1):
    """State 0,2"""
    assert t312006000_x24()
    """State 1"""
    call = t312006000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t312006000_x26()
    """State 4"""
    return 0

def t312006000_x15():
    """State 0,1"""
    assert t312006000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t312006000_x16(val5=70):
    """State 0,1"""
    call = t312006000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t312006000_x27()
    """State 3"""
    return 0

def t312006000_x17():
    """State 0,1"""
    assert t312006000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t312006000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t312006000_x37()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t312006000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t312006000_x29()
    """Unused"""
    """State 6"""
    return 0

def t312006000_x19():
    """State 0,2"""
    call = t312006000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t312006000_x20():
    """State 0,1"""
    assert t312006000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t312006000_x21():
    """State 0,1"""
    assert t312006000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t312006000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t312006000_x23(flag1=3363, flag2=3361, flag3=3362, val1=5, val2=10, val3=12, val4=70, val5=70, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t312006000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t312006000_x9(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t312006000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t312006000_x36() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t312006000_x24():
    """State 0,1"""
    assert t312006000_x25()
    """State 2"""
    return 0

def t312006000_x25():
    """State 0,1"""
    assert t312006000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t312006000_x26():
    """State 0,1"""
    call = t312006000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t312006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t312006000_x27():
    """State 0,1"""
    call = t312006000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t312006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t312006000_x28():
    """State 0,1"""
    call = t312006000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t312006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t312006000_x29():
    """State 0,1"""
    call = t312006000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t312006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t312006000_x30(text4=_, flag10=_, mode6=1):
    """State 0,5"""
    assert t312006000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t312006000_x31(text3=_, mode5=1):
    """State 0,4"""
    assert t312006000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t312006000_x32(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t312006000_x34() and CheckSpecificPersonTalkHasEnded(0)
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

def t312006000_x33(text1=_, mode3=1):
    """State 0,4"""
    assert t312006000_x34() and CheckSpecificPersonTalkHasEnded(0)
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

def t312006000_x34():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t312006000_x35():
    """State 0,1"""
    assert t312006000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t312006000_x36():
    """State 0,1"""
    assert t312006000_x1()
    """State 2"""
    return 0

def t312006000_x37():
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

def t312006000_x38():
    """State 0,1"""
    if GetEventFlag(3365):
        """State 7"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t312006000_x48()
    elif GetEventFlag(3366):
        """State 8"""
        assert t312006000_x45()
    elif GetEventFlag(3367):
        """State 6"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t312006000_x46()
    elif GetEventFlag(3368):
        """State 2"""
        pass
    elif GetEventFlag(3369):
        """State 9"""
        assert t312006000_x50()
    elif GetEventFlag(3370):
        """State 5"""
        pass
    elif GetEventFlag(3371):
        """State 10"""
        assert t312006000_x52()
    elif GetEventFlag(3371):
        """State 3"""
        pass
    else:
        """State 4"""
        pass
    """State 11"""
    return 0

def t312006000_x39():
    """State 0,1"""
    if not GetEventFlag(14002731):
        """State 3"""
        if not GetEventFlag(3371):
            """State 5"""
            # talk:31280000:"Ugh!"
            assert t312006000_x32(text2=31280000, flag9=14002731, mode4=1)
        else:
            """State 7"""
            # talk:31280020:"Ugh!"
            assert t312006000_x32(text2=31280020, flag9=14002731, mode4=1)
    elif not GetEventFlag(14002732):
        """State 4"""
        if not GetEventFlag(3371):
            """State 6"""
            # talk:31280010:"What's the matter with you?"
            # talk:31280011:"You trying to get revenge?"
            assert t312006000_x32(text2=31280010, flag9=14002732, mode4=1)
        else:
            """State 8"""
            # talk:31280030:"What's the matter with you?"
            assert t312006000_x32(text2=31280030, flag9=14002732, mode4=1)
    else:
        """State 2"""
        pass
    """State 9"""
    return 0

def t312006000_x40():
    """State 0,2"""
    if not GetEventFlag(1041339253):
        """State 3"""
        if not GetEventFlag(3371):
            """State 4"""
            # talk:31280100:"Very well."
            # talk:31280101:"If the Graven Witch put you under her spell, you must be eliminated..."
            # talk:31280102:"Before you can pose a threat to Caria."
            assert t312006000_x32(text2=31280100, flag9=1041339253, mode4=1)
        else:
            """State 5"""
            # talk:31280500:"Very well."
            # talk:31280501:"You must be eliminated..."
            # talk:31280502:"Before you can pose a threat to Caria."
            assert t312006000_x32(text2=31280500, flag9=1041339253, mode4=1)
    else:
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 6"""
    return 0

def t312006000_x41():
    """State 0,1"""
    # talk:31280300:"You...are a menace..."
    # talk:31280301:"Iji...beware..."
    assert t312006000_x33(text1=31280300, mode3=1)
    """State 2"""
    return 0

def t312006000_x42():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(3366):
            break
        else:
            """State 2"""
            # actionbutton:6000:"Talk"
            call = t312006000_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                                 flag4=6000)
            if call.Done():
                pass
            elif GetEventFlag(3366):
                continue
        """State 4"""
        Label('L0')
        return 0
    """State 3"""
    assert t312006000_x47()
    Goto('L0')

def t312006000_x43():
    """State 0,1"""
    if not GetEventFlag(1051369205):
        """State 16"""
        # talk:31200100:"Oh, Tarnished, are you?"
        # talk:31200101:"How did you slip inside, with the gate closed?"
        # talk:31200102:"Hmph. No matter."
        # talk:31200103:"If you can fell one of them, you're a champion, in my book."
        # talk:31200104:"I am Jerren. Foolish old warrior, and witness."
        # talk:31200105:"Incidentally, do you like a good festival, from time to time?"
        # talk:31200106:"Well, it's true, this fortress houses only the vanquished."
        # talk:31200107:"But when the stars align, we celebrate."
        # talk:31200108:"A war festival honoring the last battle and death of General Radahn,"
        # talk:31200109:"the mightiest demigod of the Shattering, and bearer of a Great Rune."
        assert t312006000_x31(text3=31200100, mode5=1)
        """State 2"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 3"""
        # action:23121000:"I love a good festival"
        AddTalkListData(1, 23121000, -1)
        # action:23121001:"I'm not the festive type"
        AddTalkListData(2, 23121001, -1)
        """State 4"""
        OpenConversationChoicesMenu(0)
        """State 8"""
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 12"""
            # talk:31200200:"Well, good."
            # talk:31200201:"As you should. The festival affords glory to warriors."
            # talk:31200202:"Then all you need is a little patience."
            # talk:31200203:"When the stars align, the festival will be declared."
            assert t312006000_x30(text4=31200200, flag10=1051369206, mode6=1)
        elif GetTalkListEntryResult() == 2:
            """State 13"""
            # talk:31200300:"Well, you're not much fun, are you, chum?"
            # talk:31200301:"No matter. One day you will see."
            # talk:31200302:"That true warriors bask in glory at the festival."
            assert t312006000_x31(text3=31200300, mode5=1)
        else:
            """State 9"""
            Goto('L0')
        """State 7"""
        SetEventFlag(1051369205, FlagState.On)
    elif not GetEventFlag(1051369211):
        """State 6"""
        if GetEventFlag(1051369206):
            """State 15"""
            # talk:31200400:"Have patience, mm."
            # talk:31200401:"When the stars align, the festival will be declared."
            assert t312006000_x31(text3=31200400, mode5=1)
        else:
            """State 14"""
            # talk:31200600:"One day you will see, chum."
            # talk:31200601:"That true warriors bask in glory at the festival."
            assert t312006000_x31(text3=31200600, mode5=1)
        """State 10"""
        SetEventFlag(1051369211, FlagState.On)
    else:
        """State 11"""
        if GetEventFlag(1051369206):
            """State 17"""
            # talk:31200500:"Go on, now."
            # talk:31200501:"This old geezer hasn't any use for you just yet."
            assert t312006000_x31(text3=31200500, mode5=1)
        else:
            """State 18"""
            # talk:31200700:"Go on, now."
            # talk:31200701:"This old geezer hasn't any use for you just yet."
            assert t312006000_x31(text3=31200700, mode5=1)
    """State 19"""
    Label('L0')
    return 0

def t312006000_x44():
    """State 0,1"""
    if GetEventFlag(1034509410) and not GetEventFlag(1051369210):
        """State 2"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 3"""
        # action:23121003:"About Iji"
        AddTalkListData(1, 23121003, -1)
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 4"""
        OpenConversationChoicesMenu(0)
        """State 7"""
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 8"""
            # talk:31202000:"Well, I haven't heard that name in an age."
            # talk:31202001:"Then you must serve Princess Ranni?"
            # talk:31202002:"The next time you speak to Iji, tell him this:"
            # talk:31202003:"The festival of Radahn will surely set Ranni's fate back into motion."
            # talk:31202004:"By the by… Is that old fool still hammering out weapons?"
            # talk:31202005:"His enormous frame, cramped in that little place..."
            # talk:31202006:"Bit of a haughty sort. Strange fella, when I knew him."
            # talk:31202007:"And funny thing, his swords were all blunt as stone."
            # talk:31202008:"But not one of them decayed when faced with the scarlet rot..."
            assert t312006000_x30(text4=31202000, flag10=1051369210, mode6=1)
        else:
            """State 6"""
            pass
    else:
        pass
    """State 9"""
    return 0

def t312006000_x45():
    """State 0,7"""
    if GetEventFlag(9410) and not GetEventFlag(9411):
        """State 12"""
        # talk:31203100:"Are you good and prepared, young chum?"
        # talk:31203101:"The festival begins!"
        assert t312006000_x31(text3=31203100, mode5=1)
        """State 1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 2"""
        # action:23121004:"Ready as I'll ever be"
        AddTalkListData(1, 23121004, -1)
        # action:23121005:"Not yet"
        AddTalkListData(2, 23121005, -1)
        """State 3"""
        OpenConversationChoicesMenu(0)
        """State 5"""
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 8"""
            SetEventFlag(1051362702, FlagState.On)
            assert GetEventFlag(9411) and GetCurrentStateElapsedTime() > 0.8
            """State 15"""
            # talk:31203400:"But now, we must make merry."
            # talk:31203401:"O gathering of champions, the revels begin!"
            # talk:31203402:"The celebration of war! The Radahn Festival!"
            assert t312006000_x31(text3=31203400, mode5=1)
            """State 10"""
            if not GetEventFlag(60821):
                """State 9"""
                # gesture:51:Heartening Cry
                AcquireGesture(51)
                SetEventFlag(60821, FlagState.On)
            else:
                """State 11"""
                pass
        elif GetTalkListEntryResult() == 2:
            """State 13"""
            # talk:31203600:"I see..."
            # talk:31203601:"When you are ready, come to me again."
            assert t312006000_x31(text3=31203600, mode5=1)
        else:
            """State 6"""
            pass
    else:
        """State 14"""
        # talk:31203500:"You will find the field of battle past the church ahead, upon the shore under the fort."
        # talk:31203501:"General Radahn is there, even now."
        # talk:31203502:"Divested of his wits, devouring corpses…"
        # talk:31203503:"And howling at the sky..."
        assert t312006000_x31(text3=31203500, mode5=1)
    """State 16"""
    return 0

def t312006000_x46():
    """State 0,1"""
    if not GetEventFlag(1051369235):
        """State 2"""
        # talk:31204000:"At last, the war festival has ended."
        # talk:31204001:"Brave champion, you have our gratitude."
        # talk:31204002:"The celebration was spectacular. General Radahn is surely pleased."
        # talk:31204003:"Festering with rot, and crippled by madness, all he wanted was an honourable death."
        assert t312006000_x30(text4=31204000, flag10=1051369235, mode6=1)
    elif not GetEventFlag(1051369236):
        """State 4"""
        # talk:31204100:"Finally, my work is done."
        # talk:31204101:"I am no longer bound to this fortress."
        # talk:31204102:"I have a task in mind."
        # talk:31204103:"Old business you could say. You wouldn't understand."
        # talk:31204104:"May we meet again, if the fates deign it. Brave champion."
        assert t312006000_x30(text4=31204100, flag10=1051369236, mode6=1)
    else:
        """State 3"""
        # talk:31204200:"It's time I went on my way."
        # talk:31204201:"May we meet again, if the fates deign it. Brave champion."
        assert t312006000_x31(text3=31204200, mode5=1)
    """State 5"""
    return 0

def t312006000_x47():
    """State 0"""
    while True:
        """State 4"""
        # actionbutton:6000:"Talk"
        call = t312006000_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                             flag4=6000)
        if call.Done() or call.Done():
            break
        elif GetEventFlag(1051362700) and not GetEventFlag(1051362701) and not GetEventFlag(9411):
            pass
        """State 2"""
        SetEventFlag(1051369227, FlagState.On)
        """State 3"""
        # talk:31203000:"Champions, welcome!"
        # talk:31203001:"The stars have aligned! The festival is nigh!"
        # talk:31203002:"General Radahn, mightiest demigod of the Shattering, awaits you!"
        # talk:31203003:"Champions, prepare for battle! Defeat the General, claim glory, and grab that Great Rune!"
        # talk:31203004:"A celebration of war! The Radahn Festival!"
        call = t312006000_x32(text2=31203000, flag9=1051362701, mode4=1)
        if call.Done():
            pass
        elif GetEventFlag(9411):
            """State 1"""
            pass
    """State 5"""
    return 0

def t312006000_x48():
    """State 0,1"""
    assert t312006000_x43()
    """State 2"""
    assert t312006000_x44()
    """State 3"""
    return 0

def t312006000_x49():
    """State 0,1"""
    # talk:31280200:"Rest now. Alongside the witch's corpse."
    assert t312006000_x33(text1=31280200, mode3=1)
    """State 2"""
    return 0

def t312006000_x50():
    """State 0,1"""
    assert t312006000_x51()
    """State 2"""
    return 0

def t312006000_x51():
    """State 0,1"""
    if not GetEventFlag(1041339255):
        """State 5"""
        # talk:31205000:"Ah, well met."
        # talk:31205001:"I hardly expected to see the champion of the festival here of all places."
        # talk:31205002:"You didn't...know Sellen, did you?"
        # talk:31205003:"Well, whatever the case, she's dead now."
        # talk:31205004:"Just put it behind you."
        # talk:31205005:"She was known as the Graven Witch."
        # talk:31205006:"Obsessed by the primeval current, countless sorcerers fell to her hand."
        # talk:31205007:"The most dangerous mage in the entire history of Raya Lucaria's Academy."
        assert t312006000_x31(text3=31205000, mode5=1)
        """State 2"""
        SetEventFlag(1041339255, FlagState.On)
        """State 4"""
        SetEventFlag(1034509254, FlagState.Off)
    elif not GetEventFlag(1041339256):
        """State 6"""
        # talk:31205200:"It is strange, though..."
        # talk:31205201:"The woman, she was like a husk, her soul already fled."
        # talk:31205202:"I suspect Sellen lives on, elsewhere."
        # talk:31205203:"I'm sure she'll turn up eventually, in another body."
        # talk:31205204:"A sickening thought, but one that won't stop gnawing at me."
        assert t312006000_x31(text3=31205200, mode5=1)
        """State 3"""
        SetEventFlag(1041339256, FlagState.On)
    else:
        """State 7"""
        # talk:31205300:"I suspect Sellen lives on, elsewhere."
        # talk:31205301:"I'm sure she'll turn up eventually, in another body."
        # talk:31205302:"A sickening thought, but one that won't stop gnawing at me."
        assert t312006000_x31(text3=31205300, mode5=1)
    """State 8"""
    return 0

def t312006000_x52():
    """State 0,1"""
    assert t312006000_x53()
    """State 2"""
    return 0

def t312006000_x53():
    """State 0,1"""
    if not GetEventFlag(14009355) and GetEventFlag(1034509410):
        """State 4"""
        # talk:31206000:"My thanks, for the aid given."
        # talk:31206001:"I heard from Iji that Lady Ranni might have found herself a champion."
        # talk:31206002:"But I didn't know he was talking about you."
        # talk:31206003:"You've helped me fulfil an old promise."
        # talk:31206004:"This is the least I can do for you. Please, take it."
        assert t312006000_x31(text3=31206000, mode5=1)
        """State 8"""
        Label('L0')
        # lot:104000:Ancient Dragon Smithing Stone
        assert t312006000_x3(lot1=104000)
        """State 2"""
        SetEventFlag(14009355, FlagState.On)
    elif not GetEventFlag(14009355) and not GetEventFlag(1034509410):
        """State 5"""
        # talk:31206100:"My thanks, for the aid given."
        # talk:31206101:"Always a pleasure to witness the festival champ put on a display."
        # talk:31206102:"You've helped me fulfil an old promise."
        # talk:31206103:"This is the least I can do for you. Please, take it."
        assert t312006000_x31(text3=31206100, mode5=1)
        Goto('L0')
    elif not GetEventFlag(14009356):
        """State 6"""
        # talk:31206300:"Well, I must be leaving now."
        # talk:31206301:"Brave warrior, if the fates deign it..."
        # talk:31206302:"No, we shall indeed meet again, at the next glorious tourney."
        assert t312006000_x31(text3=31206300, mode5=1)
        """State 3"""
        SetEventFlag(14009356, FlagState.On)
    else:
        """State 7"""
        # talk:31206400:"Well, I must be leaving now."
        # talk:31206401:"If the fates deign it, may we meet again, Tarnished."
        assert t312006000_x31(text3=31206400, mode5=1)
    """State 9"""
    return 0

