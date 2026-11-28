# -*- coding: utf-8 -*-
def t303016000_1():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6000:"Talk"
        call = t303016000_x5(flag1=3283, flag2=3281, flag3=3282, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                             flag4=6000, flag5=6001, flag6=1043359216, flag7=1043359217, flag8=6000, z1=1, z2=1000000,
                             z3=1000000, z4=1000000, mode1=1, mode2=1)
        assert not GetEventFlag(3285) and not GetEventFlag(3286) and not GetEventFlag(3295)
        """State 3"""
        assert t303016000_x1()
        """State 1"""
        assert GetEventFlag(3285) or GetEventFlag(3286) or GetEventFlag(3295)

def t303016000_1000():
    """State 0,2,3"""
    assert t303016000_x37()
    """State 1"""
    EndMachine(1000)
    Quit()

def t303016000_1001():
    """State 0,2,3"""
    assert t303016000_x38()
    """State 1"""
    EndMachine(1001)
    Quit()

def t303016000_1100():
    """State 0,2,3"""
    assert t303016000_x39()
    """State 1"""
    EndMachine(1100)
    Quit()

def t303016000_1101():
    """State 0,2,3"""
    assert t303016000_x40()
    """State 1"""
    EndMachine(1101)
    Quit()

def t303016000_1102():
    """State 0,2,3"""
    t303016000_x41()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t303016000_1103():
    """State 0,2,3"""
    assert t303016000_x42()
    """State 1"""
    EndMachine(1103)
    Quit()

def t303016000_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag4=6000):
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

def t303016000_x1():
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

def t303016000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t303016000_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t303016000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t303016000_x1()
    else:
        """State 4,7"""
        call = t303016000_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t303016000_x1()
    """State 9"""
    return 0

def t303016000_x4():
    """State 0,1"""
    assert t303016000_x1()
    """State 2"""
    return 0

def t303016000_x5(flag1=3283, flag2=3281, flag3=3282, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=1043359216, flag7=1043359217, flag8=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t303016000_x22(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t303016000_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t303016000_x6(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=1043359216,
                  flag7=1043359217, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t303016000_x9(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t303016000_x13(val1=val1, z1=z1)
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
            call = t303016000_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t303016000_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t303016000_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t303016000_x7(val2=10, val3=12):
    """State 0,1"""
    call = t303016000_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t303016000_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t303016000_x8(flag1=3283, val2=10, val3=12):
    """State 0,8"""
    assert t303016000_x36()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t303016000_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t303016000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t303016000_x9(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t303016000_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t303016000_x0(actionbutton1=actionbutton1, flag5=flag5, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t303016000_x10(machine1=_, val6=_):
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

def t303016000_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t303016000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t303016000_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t303016000_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t303016000_x12():
    """State 0,1"""
    assert t303016000_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t303016000_x13(val1=5, z1=1):
    """State 0,2"""
    assert t303016000_x23()
    """State 1"""
    call = t303016000_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t303016000_x25()
    """State 4"""
    return 0

def t303016000_x14():
    """State 0,1"""
    assert t303016000_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t303016000_x15(val5=12):
    """State 0,1"""
    call = t303016000_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t303016000_x26()
    """State 3"""
    return 0

def t303016000_x16():
    """State 0,1"""
    assert t303016000_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t303016000_x17(val2=10, val3=12):
    """State 0,5"""
    assert t303016000_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t303016000_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t303016000_x28()
    """Unused"""
    """State 6"""
    return 0

def t303016000_x18():
    """State 0,2"""
    call = t303016000_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t303016000_x19():
    """State 0,1"""
    assert t303016000_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t303016000_x20():
    """State 0,1"""
    assert t303016000_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t303016000_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t303016000_x22(flag1=3283, flag2=3281, flag3=3282, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=1043359216, flag7=1043359217, flag8=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t303016000_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t303016000_x8(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t303016000_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t303016000_x35() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t303016000_x23():
    """State 0,1"""
    assert t303016000_x24()
    """State 2"""
    return 0

def t303016000_x24():
    """State 0,1"""
    assert t303016000_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t303016000_x25():
    """State 0,1"""
    call = t303016000_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t303016000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t303016000_x26():
    """State 0,1"""
    call = t303016000_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t303016000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t303016000_x27():
    """State 0,1"""
    call = t303016000_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t303016000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t303016000_x28():
    """State 0,1"""
    call = t303016000_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t303016000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t303016000_x29(text4=_, flag10=_, mode6=1):
    """State 0,5"""
    assert t303016000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t303016000_x30(text3=_, mode5=1):
    """State 0,4"""
    assert t303016000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t303016000_x31(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t303016000_x33() and CheckSpecificPersonTalkHasEnded(0)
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

def t303016000_x32(text1=_, mode3=1):
    """State 0,4"""
    assert t303016000_x33() and CheckSpecificPersonTalkHasEnded(0)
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

def t303016000_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t303016000_x34():
    """State 0,1"""
    assert t303016000_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t303016000_x35():
    """State 0,1"""
    assert t303016000_x1()
    """State 2"""
    return 0

def t303016000_x36():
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

def t303016000_x37():
    """State 0,1"""
    if GetEventFlag(3285):
        """State 3"""
        assert t303016000_x43()
    elif GetEventFlag(3286):
        """State 4"""
        assert t303016000_x44()
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t303016000_x38():
    """State 0,1"""
    if not GetEventFlag(3295):
        """State 2"""
        # talk:30390900:"Death ought to be earned."
        # talk:30390901:"What am I to make of this?"
        assert t303016000_x32(text1=30390900, mode3=1)
    else:
        """State 3"""
        # talk:30390800:"Don't you see now?"
        # talk:30390801:"There is no escape from a Redeemer."
        assert t303016000_x32(text1=30390800, mode3=1)
    """State 4"""
    return 0

def t303016000_x39():
    """State 0,1"""
    SetEventFlag(1043359217, FlagState.On)
    """State 2"""
    if not GetEventFlag(3295):
        """State 3"""
        pass
    else:
        """State 4"""
        def ExitPause():
            SetEventFlag(3281, FlagState.On)
            SetEventFlag(1043359220, FlagState.On)
            SetEventFlag(1043359221, FlagState.On)
            SetEventFlag(1043352700, FlagState.On)
            RequestAnimation(90160, -1)
        assert t303016000_x46()
    """State 5"""
    return 0

def t303016000_x40():
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        """State 2"""
        if not GetEventFlag(1043352701):
            """State 3"""
            SetEventFlag(1043352701, FlagState.On)
            """State 4"""
            # talk:30390200:"Whoah, what're you playing at? (OKテイク, v303902000_ALT_3)\nWhat're you playing at?"
            call = t303016000_x32(text1=30390200, mode3=1)
            if call.Done():
                break
            elif IsAttackedBySomeone():
                pass
        else:
            """State 6"""
            return 1
    """State 5"""
    return 0

def t303016000_x41():
    """State 0,2"""
    if not GetEventFlag(1043352700):
        """State 6"""
        SetEventFlag(1043352700, FlagState.On)
        """State 4"""
        if not GetEventFlag(3295):
            """State 3"""
            if not GetEventFlag(1043359248):
                """State 5"""
                SetEventFlag(1043359248, FlagState.On)
                """State 7"""
                # talk:30390300:"..."
                # talk:30390301:"This is a little awkward."
                # talk:30390302:"There's no revenge to be had in this killing."
                assert t303016000_x31(text2=30390300, flag9=1043352700, mode4=1)
            else:
                """State 8"""
                # talk:30390400:"Not too sharp, are you?"
                # talk:30390401:"If you want to die, ask someone else."
                assert t303016000_x31(text2=30390400, flag9=1043352700, mode4=1)
        else:
            """State 9"""
            def ExitPause():
                SetEventFlag(1043352702, FlagState.On)
                SetEventFlag(1043359220, FlagState.On)
                SetEventFlag(1043359221, FlagState.On)
                RequestAnimation(90160, -1)
            assert t303016000_x45()
    else:
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 10"""
    return 0

def t303016000_x42():
    """State 0,1"""
    if not GetEventFlag(3295):
        """State 2"""
        # talk:30390700:"Oh, my Lord. Good God of Vengeance!"
        # talk:30390701:"Till grudges soak the lands..."
        assert t303016000_x32(text1=30390700, mode3=1)
    else:
        """State 3"""
        # talk:30390600:"Let it be known."
        # talk:30390601:"Wherever vengeance must be had, a Redeemer there will be..."
        assert t303016000_x32(text1=30390600, mode3=1)
    """State 4"""
    return 0

def t303016000_x43():
    """State 0,8"""
    if not GetEventFlag(1043359201):
        """State 1,7"""
        SetEventFlag(1043359245, FlagState.On)
        """State 17"""
        # talk:30300100:"Good Lord! Good God of Vengeance!"
        # talk:30300101:"Till grudges soak the lands!"
        def ExitPause():
            RequestAnimation(90161, -1)
        assert t303016000_x30(text3=30300100, mode5=1)
        """State 10"""
        assert GetCurrentStateElapsedTime() > 2.5
        """State 12"""
        # talk:30300200:"Oh..."
        # talk:30300201:"I see, you're Tarnished."
        # talk:30300202:"I am Guilbert. A Redeemer of vengeance. In all its forms."
        def ExitPause():
            RequestAnimation(90172, -1)
        assert t303016000_x29(text4=30300200, flag10=1043359201, mode6=1)
        """State 11"""
        SetEventFlag(1044359201, FlagState.On)
    elif not GetEventFlag(1043359202):
        """State 6,16"""
        # talk:30300300:"By the way..."
        # talk:30300301:"Have you heard of the crucible knights?"
        # talk:30300302:"There's one by the name of Ordovis, and I must find him."
        # talk:30300303:"He's an old hero of the Shattering, but there's a grudge out against him."
        # talk:30300304:"The Lands Between are brimming with those who cannot die. It makes for a cesspool of vengeance."
        # talk:30300305:"...Gives me a shiver just thinking about it..."
        def ExitPause():
            RequestAnimation(90172, -1)
        assert t303016000_x29(text4=30300300, flag10=1043359202, mode6=1)
    elif not GetEventFlag(1043359203):
        """State 2,13"""
        # talk:30300400:"These fellows?"
        # talk:30300401:"Who knows, just some lads who did someone wrong."
        # talk:30300402:"They got what was coming, nothing more."
        # talk:30300403:"If you're intent on revenge, pray to the God of Vengeance."
        # talk:30300404:"You'll have yourself a corpse in no time."
        def ExitPause():
            RequestAnimation(90172, -1)
        assert t303016000_x29(text4=30300400, flag10=1043359203, mode6=1)
    else:
        """State 9,15"""
        # talk:30300600:"In the Lands Between, everyone lives longer than they should."
        # talk:30300601:"They may go mad, but even so, they plead to the God of Vengeance."
        # talk:30300602:"That's why I'm here. To exact revenge for those who can't do it themselves."
        # talk:30300603:"Like someone did for me, when I...when I was but a tyke."
        def ExitPause():
            RequestAnimation(90172, -1)
        assert t303016000_x30(text3=30300600, mode5=1)
        """State 4"""
        SetEventFlag(1043359203, FlagState.Off)
        """State 5"""
        SetEventFlag(1043359204, FlagState.Off)
    """State 18"""
    Label('L0')
    return 0
    """Unused"""
    """State 3,14"""
    # talk:30300500:"You're Tarnished. Then you're here to fight, aren't you?"
    # talk:30300501:"For the Elden Ring."
    # talk:30300502:"Well, there's something you ought to know."
    # talk:30300503:"There's an aberration of a blacksmith past the checkpoint that leads to Stormveil."
    # talk:30300504:"He doesn't seem to think much of anyone or anything, but oddly, he's willing to smith weapons for Tarnished."
    # talk:30300505:"He has a fine arm. Have him take a crack at your goods."
    # talk:30300506:"...The question for me, of course, is whether he's in need of any vengeance..."
    def ExitPause():
        RequestAnimation(90172, -1)
    assert t303016000_x29(text4=30300500, flag10=1043359204, mode6=1)
    Goto('L0')

def t303016000_x44():
    """State 0,8"""
    if not GetEventFlag(1043359210):
        """State 1,2"""
        if not GetEventFlag(1044359202):
            """State 10"""
            # talk:30301100:"Ah, you..."
            # talk:30301101:"Did you defeat Ordovis of the Crucible?"
            # talk:30301102:"I could sense it. The God of Vengeance surely smiled upon that battle."
            # talk:30301103:"Heh..."
            # talk:30301104:"Maybe you're meant to be a Redeemer too..."
            def ExitPause():
                RequestAnimation(90172, -1)
            assert t303016000_x30(text3=30301100, mode5=1)
        else:
            """State 11"""
            # talk:30301000:"Oh, there you are..."
            # talk:30301001:"It must have been a dream. Strange."
            # talk:30301002:"I was fighting at your side. Against Ordovis of the Crucible."
            # talk:30301003:"It was a revenge so sweet, fit to serve the very God of Vengeance."
            # talk:30301004:"Heh..."
            # talk:30301005:"Maybe you're meant to be a Redeemer, as well..."
            def ExitPause():
                RequestAnimation(90172, -1)
            assert t303016000_x30(text3=30301000, mode5=1)
        """State 4"""
        SetEventFlag(1043359210, FlagState.On)
    elif not GetEventFlag(1043359211):
        """State 3,12"""
        # talk:30301300:"Alright, then."
        # talk:30301301:"I'm off to Stormveil Castle."
        # talk:30301302:"Lord Godrick has kept busy with his grafting..."
        # talk:30301303:"Slicing off arms like harvesting ears of wheat. He's run up a mighty debt in blood."
        # talk:30301304:"A demigod, yes, he may be..."
        # talk:30301305:"But no one escapes a Redeemer."
        def ExitPause():
            RequestAnimation(90172, -1)
        assert t303016000_x30(text3=30301300, mode5=1)
        """State 5"""
        SetEventFlag(1043359211, FlagState.On)
    elif not GetEventFlag(1043359213):
        """State 6,13"""
        # talk:30301400:"I was thinking..."
        # talk:30301401:"Godrick must have an idea."
        # talk:30301402:"About the vengeance sought by General Radahn, to whom I swore my oath."
        # talk:30301403:"...Yes, Godrick's corpse will know what to do..."
        def ExitPause():
            RequestAnimation(90172, -1)
        assert t303016000_x30(text3=30301400, mode5=1)
        """State 7"""
        SetEventFlag(1043359213, FlagState.On)
    else:
        """State 9,14"""
        # talk:30301500:"Ahh, my head is throbbing, everything is bright red..."
        # talk:30301501:"Master Radahn, is this how it feels to ferment with vengeance?"
        # talk:30301502:"I can hardly keep from trembling..."
        def ExitPause():
            RequestAnimation(90172, -1)
        assert t303016000_x30(text3=30301500, mode5=1)
    """State 15"""
    return 0

def t303016000_x45():
    """State 0,1"""
    if not GetEventFlag(1043359220) and not GetEventFlag(1043359221):
        """State 3"""
        # talk:30390000:"Well, well, you've made yourself a target of vengeance."
        # talk:30390001:"Perhaps this, too, was meant to be."
        assert t303016000_x31(text2=30390000, flag9=1043359221, mode4=1) and CheckSpecificPersonTalkHasEnded(0)
        """State 4"""
        assert t303016000_x31(text2=30390011, flag9=3281, mode4=1)
        """State 2"""
        SetEventFlag(1043359220, FlagState.On)
        SetEventFlag(1043359221, FlagState.On)
        SetEventFlag(1043352700, FlagState.On)
    else:
        """State 5"""
        # talk:30391000:"Didn't I tell you before?"
        # talk:30391001:"No one escapes a Redeemer."
        # talk:30391002:"Prepare to become an offering, once and for all."
        # talk:30391003:"Trust me, you'll rest easier as a corpse."
        assert t303016000_x31(text2=30391000, flag9=1043352702, mode4=1) and CheckSpecificPersonTalkHasEnded(0)
        """State 6"""
        assert call.Done()
    """State 7"""
    return 0

def t303016000_x46():
    """State 0,2"""
    if not GetEventFlag(1043359220) and not GetEventFlag(1043359221):
        """State 3"""
        SetEventFlag(1043352700, FlagState.On)
        """State 1"""
        if not GetEventFlag(1043359245):
            """State 5"""
            # talk:30390100:"Hello there, I don't believe we've met."
            # talk:30390101:"I'm afraid you've made yourself the object of somebody's ire."
            # talk:30390102:"As a Redeemer, I'm bound to exact revenge."
            assert t303016000_x31(text2=30390100, flag9=1043359220, mode4=1) and CheckSpecificPersonTalkHasEnded(0)
            """State 6"""
            assert t303016000_x32(text1=30390111, mode3=1)
        else:
            """State 4"""
            # talk:30390000:"Well, well, you've made yourself a target of vengeance."
            # talk:30390001:"Perhaps this, too, was meant to be."
            assert t303016000_x31(text2=30390000, flag9=1043359221, mode4=1) and CheckSpecificPersonTalkHasEnded(0)
            """State 7"""
            assert t303016000_x32(text1=30390011, mode3=1)
    else:
        pass
    """State 8"""
    return 0

