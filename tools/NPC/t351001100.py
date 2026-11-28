# -*- coding: utf-8 -*-
def t351001100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t351001100_x5(flag1=4203, flag2=4201, flag3=4202, val1=5, val2=10, val3=12, val4=50, val5=50, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    def WhilePaused():
        GiveSpEffectToSelfIf(not GetEventFlag(11009460) and not GetEventFlag(11009455), 9620)
    Quit()

def t351001100_1000():
    """State 0,2,3"""
    assert t351001100_x37()
    """State 1"""
    EndMachine(1000)
    Quit()

def t351001100_1001():
    """State 0,2,3"""
    assert t351001100_x38()
    """State 1"""
    EndMachine(1001)
    Quit()

def t351001100_1101():
    """State 0,2,3"""
    assert t351001100_x39()
    """State 1"""
    EndMachine(1101)
    Quit()

def t351001100_1102():
    """State 0,2,3"""
    t351001100_x40()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t351001100_1103():
    """State 0,2,3"""
    assert t351001100_x41()
    """State 1"""
    EndMachine(1103)
    Quit()

def t351001100_2000():
    """State 0,2,3"""
    assert t351001100_x42()
    """State 1"""
    EndMachine(2000)
    Quit()

def t351001100_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag4=6000):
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

def t351001100_x1():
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

def t351001100_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t351001100_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t351001100_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t351001100_x1()
    else:
        """State 4,7"""
        call = t351001100_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t351001100_x1()
    """State 9"""
    return 0

def t351001100_x4():
    """State 0,1"""
    assert t351001100_x1()
    """State 2"""
    return 0

def t351001100_x5(flag1=4203, flag2=4201, flag3=4202, val1=5, val2=10, val3=12, val4=50, val5=50, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t351001100_x22(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t351001100_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t351001100_x6(val1=5, val2=10, val3=12, val4=50, val5=50, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t351001100_x9(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t351001100_x13(val1=val1, z1=z1)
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
            call = t351001100_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t351001100_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t351001100_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t351001100_x7(val2=10, val3=12):
    """State 0,1"""
    call = t351001100_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t351001100_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t351001100_x8(flag1=4203, val2=10, val3=12):
    """State 0,8"""
    assert t351001100_x36()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t351001100_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t351001100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t351001100_x9(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t351001100_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t351001100_x0(actionbutton1=actionbutton1, flag5=flag5, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t351001100_x10(machine1=_, val6=_):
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

def t351001100_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t351001100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t351001100_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t351001100_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t351001100_x12():
    """State 0,1"""
    assert t351001100_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t351001100_x13(val1=5, z1=1):
    """State 0,2"""
    assert t351001100_x23()
    """State 1"""
    call = t351001100_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t351001100_x25()
    """State 4"""
    return 0

def t351001100_x14():
    """State 0,1"""
    assert t351001100_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t351001100_x15(val5=50):
    """State 0,1"""
    call = t351001100_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t351001100_x26()
    """State 3"""
    return 0

def t351001100_x16():
    """State 0,1"""
    assert t351001100_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t351001100_x17(val2=10, val3=12):
    """State 0,5"""
    assert t351001100_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t351001100_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t351001100_x28()
    """Unused"""
    """State 6"""
    return 0

def t351001100_x18():
    """State 0,2"""
    call = t351001100_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t351001100_x19():
    """State 0,1"""
    assert t351001100_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t351001100_x20():
    """State 0,1"""
    assert t351001100_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t351001100_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t351001100_x22(flag1=4203, flag2=4201, flag3=4202, val1=5, val2=10, val3=12, val4=50, val5=50, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t351001100_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t351001100_x8(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t351001100_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t351001100_x35() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t351001100_x23():
    """State 0,1"""
    assert t351001100_x24()
    """State 2"""
    return 0

def t351001100_x24():
    """State 0,1"""
    assert t351001100_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t351001100_x25():
    """State 0,1"""
    call = t351001100_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t351001100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t351001100_x26():
    """State 0,1"""
    call = t351001100_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t351001100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t351001100_x27():
    """State 0,1"""
    call = t351001100_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t351001100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t351001100_x28():
    """State 0,1"""
    call = t351001100_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t351001100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t351001100_x29(text4=_, flag10=_, mode6=1):
    """State 0,5"""
    assert t351001100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag10, FlagState.On)
    """State 1"""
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

def t351001100_x30(text3=_, mode5=1):
    """State 0,4"""
    assert t351001100_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t351001100_x31(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t351001100_x33() and CheckSpecificPersonTalkHasEnded(0)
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

def t351001100_x32(text1=_, mode3=1):
    """State 0,4"""
    assert t351001100_x33() and CheckSpecificPersonTalkHasEnded(0)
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

def t351001100_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t351001100_x34():
    """State 0,1"""
    assert t351001100_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t351001100_x35():
    """State 0,1"""
    assert t351001100_x1()
    """State 2"""
    return 0

def t351001100_x36():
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

def t351001100_x37():
    """State 0,1"""
    if GetEventFlag(4205):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t351001100_x43()
    elif GetEventFlag(4206):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t351001100_x47()
    elif GetEventFlag(4207) or GetEventFlag(1040549254):
        """State 5"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t351001100_x48()
    elif GetEventFlag(4208) or GetEventFlag(11009554):
        """State 6"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t351001100_x51()
    elif GetEventFlag(4209):
        """State 7"""
        def WhilePaused():
            RequestAnimation(90310, -1)
        assert t351001100_x52()
    elif GetEventFlag(4210):
        """State 8"""
        def WhilePaused():
            RequestAnimation(90310, -1)
        assert t351001100_x54()
    elif GetEventFlag(4211):
        """State 9"""
        assert t351001100_x56()
    else:
        """State 2"""
        pass
    """State 10"""
    return 0

def t351001100_x38():
    """State 0,1"""
    if GetEventFlag(4205) or GetEventFlag(4206) or GetEventFlag(4210):
        """State 2"""
        # talk:35180300:"I pray..."
        # talk:35180301:"That the guidance of grace abandons you."
        assert t351001100_x32(text1=35180300, mode3=1)
    else:
        """State 3"""
        # talk:35180400:"Please don't trouble us again."
        assert t351001100_x32(text1=35180400, mode3=1)
    """State 4"""
    return 0

def t351001100_x39():
    """State 0,1"""
    if not GetEventFlag(1040522710):
        """State 3"""
        # talk:35180000:"Ngh!"
        assert t351001100_x31(text2=35180000, flag9=1040522710, mode4=1)
    elif not GetEventFlag(1040522711):
        """State 4"""
        # talk:35180100:"What are you trying to achieve?"
        # talk:35180101:"Cease that!"
        assert t351001100_x31(text2=35180100, flag9=1040522711, mode4=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t351001100_x40():
    """State 0,2"""
    if not GetEventFlag(1040529253):
        """State 4"""
        # talk:35180200:"You've done it now."
        # talk:35180201:"Faith grants me strength, that I might endure."
        # talk:35180202:"O Golden Order, shine through me."
        assert t351001100_x31(text2=35180200, flag9=1040529253, mode4=1)
    else:
        """State 3"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 5"""
    return 0

def t351001100_x41():
    """State 0,1"""
    if GetEventFlag(4205) or GetEventFlag(4206) or GetEventFlag(4210):
        """State 2"""
        # talk:35180500:"O guidance...of grace..."
        # talk:35180501:"Why...can't I..."
        assert t351001100_x32(text1=35180500, mode3=1)
    else:
        """State 3"""
        # talk:35180600:"O, master..."
        # talk:35180601:"To be ever...at your side..."
        assert t351001100_x32(text1=35180600, mode3=1)
    """State 4"""
    return 0

def t351001100_x42():
    """State 0,1"""
    if GetEventFlag(4208) and GetEventFlag(11009554):
        """State 3"""
        assert t351001100_x76()
    else:
        """State 2"""
        # actionbutton:6000:"Talk"
        assert (t351001100_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                flag4=6000))
    """State 4"""
    return 0

def t351001100_x43():
    """State 0,1"""
    if GetEventFlag(3063) and GetEventFlag(11109855) and not GetEventFlag(11102812):
        """State 3"""
        assert t351001100_x45()
        """State 4"""
        Label('L0')
        assert t351001100_x58()
    else:
        """State 2"""
        call = t351001100_x44()
        if call.Get() == 1:
            Goto('L0')
        elif call.Get() == 0:
            pass
    """State 5"""
    return 0

def t351001100_x44():
    """State 0,7"""
    if not GetEventFlag(11109855):
        """State 8"""
        if not GetEventFlag(11109856):
            """State 20"""
            # talk:35100100:"Oh, I see you've just arrived."
            # talk:35100101:"Welcome to the Roundtable Hold. I'm Corhyn, a man of the cloth."
            # talk:35100102:"I teach incantations, the strength granted us by the Two Fingers,"
            # talk:35100103:"and explore the secrets of the Golden Order."
            # talk:35100104:"So that one day, if a Tarnished of the Roundtable Hold should become Elden Lord, I might counsel them,"
            # talk:35100105:"ensuring order regains its proper form, righting rule over men."
            # talk:35100106:"By the way, do you still see it? The guidance of grace."
            assert t351001100_x30(text3=35100100, mode5=1)
        else:
            """State 21"""
            # talk:35100400:"What is it?"
            # talk:35100401:"Has the guidance of grace returned to your vision?"
            assert t351001100_x30(text3=35100400, mode5=1)
        """State 1"""
        ClearPreviousMenuSelection()
        ClearTalkListData()
        """State 2"""
        # action:23511000:"I see it"
        AddTalkListData(1, 23511000, -1)
        # action:23511001:"I don't see it"
        AddTalkListData(2, 23511001, -1)
        """State 3"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 22"""
            # talk:35100200:"You do! Wonderful news."
            # talk:35100201:"Most Tarnished are blind to it these days."
            # talk:35100202:"You are something of a rare breed."
            # talk:35100203:"Well, what do you say? Care to learn an incantation of the Two Fingers?"
            assert t351001100_x30(text3=35100200, mode5=1)
            """State 18"""
            if not GetEventFlag(60841):
                """State 17"""
                # gesture:100:Prayer
                AcquireGesture(100)
                SetEventFlag(60841, FlagState.On)
            else:
                """State 19"""
                pass
            """State 10"""
            SetEventFlag(11109855, FlagState.On)
            """State 14"""
            SetEventFlag(11102814, FlagState.On)
            """State 12"""
            SetEventFlag(11102812, FlagState.On)
            Goto('L0')
        elif GetTalkListEntryResult() == 2:
            """State 11"""
            if not GetEventFlag(11109856):
                """State 23"""
                # talk:35100300:"Ah, well, that is unfortunate."
                # talk:35100301:"But no cause for despair."
                # talk:35100302:"It's likely a temporary condition, I'm told. For whatever reason, it happens from time to time."
                # talk:35100303:"Just keep your chin up, and stay the path."
                # talk:35100304:"I pray the great guidance of grace returns to you."
                assert t351001100_x30(text3=35100300, mode5=1)
                """State 6"""
                SetEventFlag(11109856, FlagState.On)
                """State 15"""
                SetEventFlag(11102814, FlagState.On)
            else:
                """State 24"""
                # talk:35100500:"Ah, I see."
                # talk:35100501:"Just keep your chin up, and stay the path."
                # talk:35100502:"I pray the great guidance of grace returns to you."
                assert t351001100_x30(text3=35100500, mode5=1)
            """State 16"""
            SetEventFlag(11102812, FlagState.On)
        else:
            """State 5"""
            pass
        """State 27"""
        return 0
    else:
        """State 9"""
        if not GetEventFlag(11102812):
            """State 26"""
            # talk:35101100:"Ah, you appear to be doing well. Very good."
            # talk:35101101:"Well then. Would you like to learn an incantation?"
            assert t351001100_x30(text3=35101100, mode5=1)
            """State 13"""
            SetEventFlag(11102812, FlagState.On)
        else:
            """State 25"""
            # talk:35101000:"Further study of incantations, is it?"
            # talk:35101001:"I can happily spare the time, and applaud your enthusiasm."
            assert t351001100_x30(text3=35101000, mode5=1)
    """State 28"""
    Label('L0')
    return 1

def t351001100_x45():
    """State 0,1"""
    if GetEventFlag(11109858) and not GetEventFlag(11109859):
        """State 4"""
        # talk:35102000:"Ah, I had been waiting for your return."
        # talk:35102001:"I've decided to leave the Roundtable Hold after all."
        # talk:35102002:"As I mentioned, I'm off in search of the noble Goldmask."
        # talk:35102003:"We may not meet again for some time."
        # talk:35102004:"If there's any incantations you wish to learn, now's the moment."
        assert t351001100_x30(text3=35102000, mode5=1)
        """State 2"""
        Label('L0')
        SetEventFlag(11109859, FlagState.On)
        """State 3"""
        Label('L1')
        SetEventFlag(11102813, FlagState.On)
    elif not GetEventFlag(11109858) and not GetEventFlag(11109859):
        """State 5"""
        # talk:35102100:"Ah, I had been waiting for your return."
        # talk:35102101:"I've decided to leave the Roundtable Hold."
        # talk:35102102:"I'm off in search of a noble scholar known as the Goldmask, to beg his instruction."
        # talk:35102103:"We may not meet again for some time."
        # talk:35102104:"If there's any incantations you wish to learn, now's the moment."
        assert t351001100_x30(text3=35102100, mode5=1)
        Goto('L0')
    elif not GetEventFlag(11102813):
        """State 7"""
        # talk:35101100:"Ah, you appear to be doing well. Very good."
        # talk:35101101:"Well then. Would you like to learn an incantation?"
        assert t351001100_x30(text3=35101100, mode5=1)
        Goto('L1')
    else:
        """State 6"""
        # talk:35101000:"Further study of incantations, is it?"
        # talk:35101001:"I can happily spare the time, and applaud your enthusiasm."
        assert t351001100_x30(text3=35101000, mode5=1)
    """State 8"""
    return 0

def t351001100_x46():
    """State 0,2"""
    if not GetEventFlag(1040529259):
        """State 1"""
        if not GetEventFlag(1040529255):
            """State 5"""
            # talk:35103000:"Ah, look who we have here."
            # talk:35103001:"How delightful, to meet a familiar face, even after departing the Roundtable Hold."
            # talk:35103002:"I've been doing some learning of my own since then, actually."
            # talk:35103003:"And will happily pass it along to you."
            assert t351001100_x30(text3=35103000, mode5=1)
            """State 3"""
            SetEventFlag(1040529255, -1)
        elif not GetEventFlag(1040522712):
            """State 6"""
            # talk:35101100:"Ah, you appear to be doing well. Very good."
            # talk:35101101:"Well then. Would you like to learn an incantation?"
            assert t351001100_x30(text3=35101100, mode5=1)
        else:
            """State 7"""
            # talk:35101000:"Further study of incantations, is it?"
            # talk:35101001:"I can happily spare the time, and applaud your enthusiasm."
            assert t351001100_x30(text3=35101000, mode5=1)
            Goto('L0')
        """State 4"""
        SetEventFlag(1040522712, FlagState.On)
    else:
        """State 8"""
        # talk:35103700:"I will soon leave to join the noble Goldmask."
        # talk:35103701:"It is entirely thanks to you. You have my sincerest gratitude."
        assert t351001100_x30(text3=35103700, mode5=1)
    """State 9"""
    Label('L0')
    return 0

def t351001100_x47():
    """State 0,1"""
    assert t351001100_x46()
    """State 2"""
    assert t351001100_x58()
    """State 3"""
    return 0

def t351001100_x48():
    """State 0,1"""
    assert t351001100_x49()
    """State 2"""
    assert t351001100_x58()
    """State 3"""
    return 0

def t351001100_x49():
    """State 0,1"""
    if not GetEventFlag(1040549205):
        """State 4"""
        # talk:35104000:"Ah, we meet yet again."
        # talk:35104001:"Thanks to you, I have become acquainted with the noble Goldmask himself,"
        # talk:35104002:"and taken my place by his side, as you can see."
        # talk:35104003:"Have no fear, I will still teach you incantations, as before."
        # talk:35104004:"Though we must do so quietly, such that we not disturb the great master's cogitation."
        assert t351001100_x30(text3=35104000, mode5=1)
        """State 2"""
        SetEventFlag(1040549205, FlagState.On)
        """State 3"""
        Label('L0')
        SetEventFlag(1040542702, FlagState.On)
    elif not GetEventFlag(1040542702):
        """State 5"""
        # talk:35104200:"Ah, you appear to be doing well. Very good."
        # talk:35104201:"Well then. Would you like to learn an incantation?"
        assert t351001100_x30(text3=35104200, mode5=1)
        Goto('L0')
    else:
        """State 6"""
        # talk:35104100:"Further study of incantations, is it?"
        # talk:35104101:"Indeed, I applaud your enthusiasm."
        assert t351001100_x30(text3=35104100, mode5=1)
    """State 7"""
    return 0

def t351001100_x50():
    """State 0,2"""
    if not GetEventFlag(11009555) or GetEventFlag(11009455):
        """State 6"""
        if not GetEventFlag(11009460):
            """State 11"""
            # talk:35104700:"Oh, was that you? Sorry, I hardly noticed."
            # talk:35104701:"I'm a little shaken since the master ceased his movements."
            assert t351001100_x30(text3=35104700, mode5=1)
            """State 7"""
            SetEventFlag(11009460, FlagState.On)
        else:
            """State 8"""
            if not GetEventFlag(11009455):
                """State 1"""
                if not GetEventFlag(11002732):
                    """State 12"""
                    # talk:35104900:"Oh, was that you?"
                    # talk:35104901:"Yes, the master is still ceased."
                    # talk:35104902:"And after coming all this way... Why now, of all times?"
                    assert t351001100_x30(text3=35104900, mode5=1)
                else:
                    """State 14"""
                    # talk:35104800:"Did you need something else?"
                    assert t351001100_x30(text3=35104800, mode5=1)
                    Goto('L0')
            else:
                """State 9"""
                if not GetEventFlag(11002732):
                    """State 15"""
                    # talk:35104200:"Ah, you appear to be doing well. Very good."
                    # talk:35104201:"Well then. Would you like to learn an incantation?"
                    assert t351001100_x30(text3=35104200, mode5=1)
                    """State 10"""
                    SetEventFlag(11002732, FlagState.On)
                    Goto('L0')
                else:
                    """State 16"""
                    # talk:35104100:"Further study of incantations, is it?"
                    # talk:35104101:"Indeed, I applaud your enthusiasm."
                    assert t351001100_x30(text3=35104100, mode5=1)
                    Goto('L0')
        """State 3"""
        SetEventFlag(11002732, FlagState.On)
    else:
        """State 13"""
        # talk:35105100:"What on earth did you do to the master?"
        # talk:35105101:"Well, not that I'm complaining."
        # talk:35105102:"Master's finger moves again, resuming his cogitation; more than good enough for me."
        # talk:35105103:"I haven't the words to thank you."
        # talk:35105104:"So I'd like to pass this on to you instead."
        # talk:35105105:"A glimpse into the heart of the Golden Order, documented by yours truly."
        assert t351001100_x30(text3=35105100, mode5=1)
        """State 4"""
        SetEventFlag(11009455, FlagState.On)
        """State 5"""
        SetEventFlag(11002732, FlagState.On)
    """State 17"""
    Label('L0')
    return 0

def t351001100_x51():
    """State 0,1"""
    assert t351001100_x50()
    """State 2"""
    assert t351001100_x58()
    """State 3"""
    return 0

def t351001100_x52():
    """State 0,1"""
    assert t351001100_x53()
    """State 2"""
    assert t351001100_x58()
    """State 3"""
    return 0

def t351001100_x53():
    """State 0,4"""
    if not GetEventFlag(1051569361):
        """State 1"""
        if not GetEventFlag(1051569355):
            """State 5"""
            # talk:35106000:"Ah, nice to see you."
            # talk:35106001:"I can't believe you've come all this way."
            assert t351001100_x30(text3=35106000, mode5=1)
            """State 2"""
            SetEventFlag(1051569355, FlagState.On)
        elif not GetEventFlag(1051562732):
            """State 6"""
            # talk:35106200:"Ah, nice to see you."
            # talk:35106201:"Do you need...something else?"
            assert t351001100_x30(text3=35106200, mode5=1)
        else:
            """State 7"""
            # talk:35106100:"Do you need...something else?"
            assert t351001100_x30(text3=35106100, mode5=1)
            Goto('L0')
        """State 3"""
        SetEventFlag(1051562732, FlagState.On)
    else:
        """State 8"""
        # talk:35106710:"It will make me forget, you say?"
        # talk:35106711:"So that I can push aside these frightful thoughts..."
        # talk:35106712:"Ha...ha ha..."
        # talk:35106713:"Would that I could... Would that I could..."
        assert t351001100_x30(text3=35106710, mode5=1)
    """State 9"""
    Label('L0')
    return 0

def t351001100_x54():
    """State 0,1"""
    assert t351001100_x55()
    """State 2"""
    return 0

def t351001100_x55():
    """State 0,1"""
    # talk:35107000:"Oh, it's you."
    # talk:35107001:"I've finally come to understand."
    # talk:35107002:"The master was nothing more than a madman."
    # talk:35107003:"Enchanted by a vain and ruinous delusion, he rejected the perfection of the Golden Order,"
    # talk:35107004:"seeking to supplant our glorious faith with his own!"
    # talk:35107005:"Could there be a more pitiable comedy?"
    # talk:35107006:"Look at it. The culmination of perfection, burning, before our very eyes!"
    # talk:35107007:"Ha...ha ha ha..."
    assert t351001100_x29(text4=35107000, flag10=11059207, mode6=1)
    """State 2"""
    return 0

def t351001100_x56():
    """State 0,1"""
    assert t351001100_x57()
    """State 2"""
    return 0

def t351001100_x57():
    """State 0,1"""
    # talk:35108000:"Master...where did you go?"
    # talk:35108001:"I'm right here. Please, show me."
    # talk:35108002:"Your finger. Your rhythms, and calculus."
    # talk:35108003:"Let me document the motions..."
    # talk:35108004:"Master...master..."
    # talk:35108005:"Where did you go?"
    assert t351001100_x29(text4=35108000, flag10=1051569362, mode6=1)
    """State 2"""
    return 0

def t351001100_x58():
    """State 0"""
    while True:
        """State 1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 8"""
        assert t351001100_x61()
        """State 13"""
        assert t351001100_x75()
        """State 9"""
        assert t351001100_x71()
        """State 14"""
        assert t351001100_x73()
        """State 2"""
        # action:23510000:"Study incantations"
        AddTalkListData(1, 23510000, -1)
        # action:23510001:"Talk"
        AddTalkListDataIf(GetEventFlag(11109857), 50, 23510001, -1)
        # action:23510002:"About the noble Goldmask"
        AddTalkListDataIf(GetEventFlag(1040529256), 50, 23510002, -1)
        # action:23510003:"Tell the noble Goldmask's whereabouts"
        AddTalkListDataIf(GetEventFlag(1040529258), 50, 23510003, -1)
        # action:23510004:"About the noble Goldmask"
        AddTalkListDataIf(GetEventFlag(1040549206), 50, 23510004, -1)
        # action:23510005:"About the noble Goldmask"
        AddTalkListDataIf(GetEventFlag(11009456), 50, 23510005, -1)
        # action:23510006:"About the noble Goldmask"
        AddTalkListDataIf(GetEventFlag(11009458), 50, 23510006, -1)
        # action:23510007:"About the noble Goldmask"
        AddTalkListDataIf(GetEventFlag(1051569356), 50, 23510007, -1)
        # action:23510008:"About the noble Goldmask"
        AddTalkListDataIf(GetEventFlag(1051569358), 50, 23510008, -1)
        # action:23510009:"Give Tonic of Forgetfulness"
        AddTalkListDataIf(GetEventFlag(1051569360), 50, 23510009, -1)
        # action:23510010:"Give a prayerbook"
        AddTalkListDataIf(GetEventFlag(11109886), 75, 23510010, -1)
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 6"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 3"""
        if GetTalkListEntryResult() == 1:
            """State 4"""
            OpenRegularShop(100350, 100399)
            RecordPlayLog(5)
            """State 5"""
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            continue
        elif GetTalkListEntryResult() == 50:
            """State 10"""
            call = t351001100_x66()
            if call.Get() == 0 and CheckSpecificPersonTalkHasEnded(0):
                continue
            elif call.Get() == 1 and CheckSpecificPersonTalkHasEnded(0):
                pass
        elif GetTalkListEntryResult() == 75:
            """State 7"""
            SetEventFlag(11102815, FlagState.Off)
            SetEventFlag(11102816, FlagState.Off)
            """State 12"""
            assert t351001100_x74() and CheckSpecificPersonTalkHasEnded(0)
            continue
        else:
            """State 11"""
            assert t351001100_x72()
        """State 15"""
        return 0

def t351001100_x59():
    """State 0,1"""
    if not GetEventFlag(11109858) and GetEventFlag(132) and not GetEventFlag(11102814) and not GetEventFlag(11109859):
        """State 2"""
        SetEventFlag(11109857, FlagState.On)
    else:
        """State 3"""
        pass
    """State 4"""
    return 0

def t351001100_x60():
    """State 0,1"""
    if GetEventFlag(11109857):
        """State 4"""
        # talk:35101500:"There's something I should mention to you, as well."
        # talk:35101501:"I'm thinking of leaving the Roundtable Hold."
        # talk:35101502:"Do you know of the noble Goldmask?"
        # talk:35101503:"Though he was but a Tarnished, living outside the Lands Between,"
        # talk:35101504:"he was a great scholar, who foresaw the coming guidance of grace."
        # talk:35101505:"And now, I hear he has come to the Lands Between alone, to contemplate the Golden Order..."
        # talk:35101506:"I wish nothing more than to seek his instruction, and perhaps even help him in his research."
        assert t351001100_x30(text3=35101500, mode5=1)
        """State 3"""
        SetEventFlag(11109858, FlagState.On)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t351001100_x61():
    """State 0,1"""
    SetEventFlag(11109857, FlagState.Off)
    SetEventFlag(1040529256, FlagState.Off)
    SetEventFlag(1040529258, FlagState.Off)
    SetEventFlag(1040549206, FlagState.Off)
    SetEventFlag(11009456, FlagState.Off)
    SetEventFlag(11009458, FlagState.Off)
    SetEventFlag(1051569356, FlagState.Off)
    SetEventFlag(1051569358, FlagState.Off)
    SetEventFlag(1051569360, FlagState.Off)
    """State 2"""
    return 0

def t351001100_x62():
    """State 0,1"""
    if not GetEventFlag(1040549255) and not GetEventFlag(1040529259):
        """State 2"""
        SetEventFlag(1040529256, FlagState.On)
    elif GetEventFlag(1040549255) and not GetEventFlag(1040529259):
        """State 4"""
        SetEventFlag(1040529258, FlagState.On)
    else:
        """State 3"""
        pass
    """State 5"""
    return 0

def t351001100_x63():
    """State 0,1"""
    if not GetEventFlag(1040549207):
        """State 2"""
        SetEventFlag(1040549206, FlagState.On)
    else:
        """State 3"""
        pass
    """State 4"""
    return 0

def t351001100_x64():
    """State 0,1"""
    if not GetEventFlag(11009455):
        """State 2"""
        SetEventFlag(11009456, FlagState.On)
    elif GetEventFlag(11009455) and not GetEventFlag(11009459):
        """State 4"""
        SetEventFlag(11009458, FlagState.On)
    else:
        """State 3"""
        pass
    """State 5"""
    return 0

def t351001100_x65():
    """State 0,1"""
    if not GetEventFlag(1051569357):
        """State 2"""
        SetEventFlag(1051569356, FlagState.On)
    elif GetEventFlag(1051569357) and not GetEventFlag(1051569359):
        """State 3"""
        SetEventFlag(1051569358, FlagState.On)
    # goods:8128:Tonic of Forgetfulness
    elif ComparePlayerInventoryNumber(ItemType.Goods, 8128, CompareType.GreaterOrEqual, 1, False) and not GetEventFlag(1051569361):
        """State 4"""
        SetEventFlag(1051569360, FlagState.On)
    else:
        """State 5"""
        pass
    """State 6"""
    return 0

def t351001100_x66():
    """State 0,1"""
    if GetEventFlag(4205):
        """State 3"""
        assert t351001100_x60()
    elif GetEventFlag(4206):
        """State 4"""
        assert t351001100_x67()
    elif GetEventFlag(4207) or GetEventFlag(1040549254):
        """State 5"""
        assert t351001100_x68()
    elif GetEventFlag(4208) or GetEventFlag(11009554):
        """State 6"""
        assert t351001100_x69()
    elif GetEventFlag(4209):
        """State 7"""
        call = t351001100_x70()
        if call.Get() == 0:
            pass
        elif call.Get() == 1:
            """State 9"""
            return 1
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t351001100_x67():
    """State 0,1"""
    if GetEventFlag(1040529256):
        """State 4"""
        # talk:35103500:"I'm yet to find the noble Goldmask."
        # talk:35103501:"I suppose he'll be closer to the Erdtree."
        # talk:35103502:"The path ahead might be perilous, but tread it I shall."
        # talk:35103503:"Since departing the Roundtable Hold, I've come to understand, in my solitude,"
        # talk:35103504:"How little it is I truly know..."
        assert t351001100_x30(text3=35103500, mode5=1)
    elif GetEventFlag(1040529258):
        """State 5"""
        # talk:35103600:"Do...do you sport with me!?"
        # talk:35103601:"From your description, it can be no other than the Goldmask himself!"
        # talk:35103602:"Of course, of course, I knew he would be close by."
        # talk:35103603:"Bless the Golden Order, and its benevolent rays."
        # talk:35103604:"And to you too. My sincerest thanks."
        assert t351001100_x30(text3=35103600, mode5=1)
        """State 2"""
        SetEventFlag(1040529259, FlagState.On)
    else:
        """State 3"""
        pass
    """State 6"""
    return 0

def t351001100_x68():
    """State 0,1"""
    if GetEventFlag(1040549206):
        """State 4"""
        # talk:35104500:"The master is always deep in contemplation."
        # talk:35104501:"While I frantically attempt to record his wisdom; the movement of his finger."
        # talk:35104502:"And though I am yet to comprehend even the daintiest morsel of his wisdom..."
        # talk:35104503:"I know that this, this is my life's calling."
        # talk:35104504:"The Golden Order has bestowed me, talentless as I am, the great duty of documentarian."
        assert t351001100_x30(text3=35104500, mode5=1)
        """State 2"""
        SetEventFlag(1040549207, FlagState.On)
    else:
        """State 3"""
        pass
    """State 5"""
    return 0

def t351001100_x69():
    """State 0,1"""
    if GetEventFlag(11009456):
        """State 5"""
        if not GetEventFlag(11009457):
            """State 6"""
            # talk:35105000:"The master's reflections had heightened as we neared the Erdtree."
            # talk:35105001:"While still a precise calculus, the rhythms grew increasingly wild."
            # talk:35105002:"Until he simply ceased."
            # talk:35105003:"Now the master is facing quite the puzzle."
            # talk:35105004:"The Golden Order is founded on the principle that Marika is the one true god. However..."
            # talk:35105005:"The name of Marika's second husband, King Consort Radagon, also appeared..."
            # talk:35105006:"Who exactly was Radagon?"
            # talk:35105007:"The master is stumped."
            # talk:35105008:"His finger has remained still, ever since Radagon's name was discovered."
            # talk:35105009:"Curse my mediocre mind."
            # talk:35105010:"The master only has me, and here I fail him..."
            assert t351001100_x30(text3=35105000, mode5=1)
            """State 3"""
            SetEventFlag(11009457, FlagState.On)
        else:
            """State 8"""
            # talk:35105300:"Who exactly was Radagon?"
            # talk:35105301:"The master is stumped."
            # talk:35105302:"His finger has remained still, ever since Radagon's name was discovered."
            # talk:35105303:"But oh, how important could it really be?"
            # talk:35105304:"The Erdtree, heart of the Golden Order, lies before our very eyes!"
            # talk:35105305:"Why must these qualms come to you now?"
            # talk:35105306:"We were on the very cusp!"
            assert t351001100_x30(text3=35105300, mode5=1)
    elif GetEventFlag(11009458):
        """State 7"""
        # talk:35105200:"To think, that Radagon was Marika herself."
        # talk:35105201:"Or at least, such is all I can interpret from the rhythm and calculus of his finger."
        # talk:35105202:"How would such a thing even have been possible, I wonder."
        # talk:35105203:"Sadly, I cannot comprehend it, myself."
        # talk:35105204:"Do you have a fuller understanding of the matter?"
        # talk:35105205:"..."
        # talk:35105206:"Well, either way, I can continue my documentation."
        # talk:35105207:"In truth it matters very little whether I understand the master's thoughts or not,"
        # talk:35105208:"I am merely his scribe. It is my sole and unwavering purpose."
        assert t351001100_x30(text3=35105200, mode5=1)
        """State 4"""
        SetEventFlag(11009459, FlagState.On)
    else:
        """State 2"""
        pass
    """State 9"""
    return 0

def t351001100_x70():
    """State 0,1"""
    if GetEventFlag(1051569356):
        """State 6"""
        # talk:35106500:"I've…been gripped by a terrifying thought."
        # talk:35106501:"The rhythms and calculus of the master's finger..."
        # talk:35106502:"betray a suspicion of the holism of the Golden Order."
        # talk:35106503:"A conceit, I am afraid, that cannot be overlooked."
        # talk:35106504:"Oh, but how could this be?"
        # talk:35106505:"I dread to even entertain the possibility..."
        # talk:35106506:"but somehow, I cannot cast aside my doubts about the master."
        # talk:35106507:"Tell me, have I simply lost my head?"
        # talk:35106508:"Only, if the master were true to the Golden Order,"
        # talk:35106509:"why would he think to breach this forbidden mount of fire?"
        assert t351001100_x30(text3=35106500, mode5=1)
        """State 2"""
        SetEventFlag(1051569357, FlagState.On)
    elif GetEventFlag(1051569358):
        """State 7"""
        # talk:35106600:"Oh master, put my mind at ease."
        # talk:35106601:"Dispel these fearsome thoughts."
        # talk:35106602:"I want to place my trust in you, to be your scribe."
        # talk:35106603:"<sobbing>"
        assert t351001100_x30(text3=35106600, mode5=1)
        """State 4"""
        SetEventFlag(1051569359, FlagState.On)
    elif GetEventFlag(1051569360):
        """State 8"""
        # talk:35106700:"What...is this?"
        # talk:35106701:"It will make me forget, you say?"
        # talk:35106702:"So that I can push aside these frightful thoughts..."
        # talk:35106703:"Ha...ha ha..."
        # talk:35106704:"Would that I could... Would that I could..."
        assert t351001100_x30(text3=35106700, mode5=1)
        """State 5"""
        SetEventFlag(1051569361, FlagState.On)
        """State 10"""
        return 1
    else:
        """State 3"""
        pass
    """State 9"""
    return 0

def t351001100_x71():
    """State 0,1"""
    if GetEventFlag(4205):
        """State 3"""
        assert t351001100_x59()
    elif GetEventFlag(4206):
        """State 4"""
        assert t351001100_x62()
    elif GetEventFlag(4207) or GetEventFlag(1040549254):
        """State 5"""
        assert t351001100_x63()
    elif GetEventFlag(4208) or GetEventFlag(11009554):
        """State 6"""
        assert t351001100_x64()
    elif GetEventFlag(4209):
        """State 7"""
        assert t351001100_x65()
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t351001100_x72():
    """State 0,1"""
    if GetEventFlag(4205) or GetEventFlag(4206):
        """State 3"""
        # talk:35101200:"May the Golden Order shine through you."
        assert t351001100_x30(text3=35101200, mode5=1)
    elif GetEventFlag(4207):
        """State 4"""
        # talk:35104300:"May the Golden Order shine through you."
        assert t351001100_x30(text3=35104300, mode5=1)
    elif GetEventFlag(4209) and GetEventFlag(1051569361):
        """State 5"""
        # talk:35104300:"May the Golden Order shine through you."
        assert t351001100_x30(text3=35104300, mode5=1)
    else:
        """State 2"""
        pass
    """State 6"""
    return 0

def t351001100_x73():
    """State 0"""
    while True:
        """State 1"""
        # goods:8855:Fire Monks' Prayerbook
        if (ComparePlayerInventoryNumber(ItemType.Goods, 8855, CompareType.GreaterOrEqual, 1, False) and not GetEventFlag(11109860)
            and not GetEventFlag(11109874)):
            """State 2"""
            SetEventFlag(11109860, FlagState.On)
        # goods:8856:Giant's Prayerbook
        elif (ComparePlayerInventoryNumber(ItemType.Goods, 8856, CompareType.GreaterOrEqual, 1, False) and not
              GetEventFlag(11109861) and not GetEventFlag(11109875)):
            """State 3"""
            SetEventFlag(11109861, FlagState.On)
        # goods:8857:Godskin Prayerbook
        elif (ComparePlayerInventoryNumber(ItemType.Goods, 8857, CompareType.GreaterOrEqual, 1, False) and not
              GetEventFlag(11109862) and not GetEventFlag(11109876)):
            """State 4"""
            SetEventFlag(11109862, FlagState.On)
        # goods:8858:Two Fingers' Prayerbook
        elif (ComparePlayerInventoryNumber(ItemType.Goods, 8858, CompareType.GreaterOrEqual, 1, False) and not
              GetEventFlag(11109863) and not GetEventFlag(11109877)):
            """State 5"""
            SetEventFlag(11109863, FlagState.On)
        # goods:8859:Assassin's Prayerbook
        elif (ComparePlayerInventoryNumber(ItemType.Goods, 8859, CompareType.GreaterOrEqual, 1, False) and not
              GetEventFlag(11109864) and not GetEventFlag(11109878)):
            """State 9"""
            SetEventFlag(11109864, FlagState.On)
        # goods:8862:Golden Order Principia
        elif (ComparePlayerInventoryNumber(ItemType.Goods, 8862, CompareType.GreaterOrEqual, 1, False) and not
              GetEventFlag(11109867) and not GetEventFlag(11109881)):
            """State 8"""
            SetEventFlag(11109867, FlagState.On)
        # goods:8863:[ERROR]Golden Order Principles
        elif (ComparePlayerInventoryNumber(ItemType.Goods, 8863, CompareType.GreaterOrEqual, 1, False) and not
              GetEventFlag(11109868) and not GetEventFlag(11109882)):
            """State 10"""
            SetEventFlag(11109868, FlagState.On)
        # goods:8864:Dragon Cult Prayerbook
        elif (ComparePlayerInventoryNumber(ItemType.Goods, 8864, CompareType.GreaterOrEqual, 1, False) and not
              GetEventFlag(11109869) and not GetEventFlag(11109883)):
            """State 11"""
            SetEventFlag(11109869, FlagState.On)
        # goods:8865:Ancient Dragon Prayerbook
        elif (ComparePlayerInventoryNumber(ItemType.Goods, 8865, CompareType.GreaterOrEqual, 1, False) and not
              GetEventFlag(11109870) and not GetEventFlag(11109884)):
            """State 12"""
            SetEventFlag(11109870, FlagState.On)
        else:
            """State 7,13"""
            return 0
        """State 6"""
        SetEventFlag(11109886, FlagState.On)

def t351001100_x74():
    """State 0"""
    while True:
        """State 1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 38"""
        assert t351001100_x61()
        """State 34"""
        assert t351001100_x75()
        """State 33"""
        assert t351001100_x73()
        """State 30"""
        if GetEventFlag(11109886):
            """State 2"""
            # action:23510018:"Give the Golden Order Principia"
            AddTalkListDataIf(GetEventFlag(11109867), 8, 23510018, -1)
            # action:23510019:"Give the Golden Order Canon"
            AddTalkListDataIf(GetEventFlag(11109868), 9, 23510019, -1)
            # action:23510011:"Give the Fire Monks' Prayerbook"
            AddTalkListDataIf(GetEventFlag(11109860), 1, 23510011, -1)
            # action:23510012:"Give the Giant's Prayerbook"
            AddTalkListDataIf(GetEventFlag(11109861), 2, 23510012, -1)
            # action:23510013:"Give the Godskin Prayerbook"
            AddTalkListDataIf(GetEventFlag(11109862), 3, 23510013, -1)
            # action:23510014:"Give the Two Fingers' Prayerbook"
            AddTalkListDataIf(GetEventFlag(11109863), 4, 23510014, -1)
            # action:23510015:"Give the Assassin's Prayerbook"
            AddTalkListDataIf(GetEventFlag(11109864), 5, 23510015, -1)
            # action:23510016:"Give the Erdtree Prayerbook"
            AddTalkListDataIf(GetEventFlag(11109865), 6, 23510016, -1)
            # action:23510017:"Give the Erdtree Codex"
            AddTalkListDataIf(GetEventFlag(11109866), 7, 23510017, -1)
            # action:23510020:"Give the Dragon Cult Prayerbook"
            AddTalkListDataIf(GetEventFlag(11109869), 10, 23510020, -1)
            # action:23510021:"Give the Ancient Dragon Prayerbook"
            AddTalkListDataIf(GetEventFlag(11109870), 11, 23510021, -1)
            # action:23510022:"Don't give a prayerbook"
            AddTalkListData(99, 23510022, -1)
            """State 3"""
            ShowShopMessage(TalkOptionsType.Regular)
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 5"""
            if GetTalkListEntryResult() == 8:
                """State 6"""
                SetEventFlag(11109881, FlagState.On)
                """State 7"""
                # goods:8862:Golden Order Principia
                PlayerEquipmentQuantityChange(ItemType.Goods, 8862, -1)
            elif GetTalkListEntryResult() == 9:
                """State 9"""
                SetEventFlag(11109882, FlagState.On)
                """State 8"""
                # goods:8863:[ERROR]Golden Order Principles
                PlayerEquipmentQuantityChange(ItemType.Goods, 8863, -1)
            elif (GetTalkListEntryResult() == 1 or GetTalkListEntryResult() == 2 or GetTalkListEntryResult() ==
                  3 or GetTalkListEntryResult() == 4 or GetTalkListEntryResult() == 5 or GetTalkListEntryResult()
                  == 6 or GetTalkListEntryResult() == 7 or GetTalkListEntryResult() == 10 or GetTalkListEntryResult()
                  == 11):
                """State 14"""
                if GetTalkListEntryResult() == 1:
                    """State 10"""
                    SetEventFlag(11109874, FlagState.On)
                    """State 11"""
                    # goods:8855:Fire Monks' Prayerbook
                    PlayerEquipmentQuantityChange(ItemType.Goods, 8855, -1)
                elif GetTalkListEntryResult() == 2:
                    """State 13"""
                    SetEventFlag(11109875, FlagState.On)
                    """State 12"""
                    # goods:8856:Giant's Prayerbook
                    PlayerEquipmentQuantityChange(ItemType.Goods, 8856, -1)
                elif GetTalkListEntryResult() == 3:
                    """State 19"""
                    SetEventFlag(11109876, FlagState.On)
                    """State 18"""
                    # goods:8857:Godskin Prayerbook
                    PlayerEquipmentQuantityChange(ItemType.Goods, 8857, -1)
                elif GetTalkListEntryResult() == 4:
                    """State 16"""
                    SetEventFlag(11109877, FlagState.On)
                    """State 17"""
                    # goods:8858:Two Fingers' Prayerbook
                    PlayerEquipmentQuantityChange(ItemType.Goods, 8858, -1)
                elif GetTalkListEntryResult() == 5:
                    """State 27"""
                    SetEventFlag(11109878, FlagState.On)
                    """State 26"""
                    # goods:8859:Assassin's Prayerbook
                    PlayerEquipmentQuantityChange(ItemType.Goods, 8859, -1)
                elif GetTalkListEntryResult() == 6:
                    """State 24"""
                    SetEventFlag(11109879, FlagState.On)
                    """State 25"""
                    # goods:8860:Erdtree Prayerbook
                    PlayerEquipmentQuantityChange(ItemType.Goods, 8860, -1)
                elif GetTalkListEntryResult() == 7:
                    """State 20"""
                    SetEventFlag(11109880, FlagState.On)
                    """State 21"""
                    # goods:8861:Erdtree Codex
                    PlayerEquipmentQuantityChange(ItemType.Goods, 8861, -1)
                elif GetTalkListEntryResult() == 10:
                    """State 23"""
                    SetEventFlag(11109883, FlagState.On)
                    """State 22"""
                    # goods:8864:Dragon Cult Prayerbook
                    PlayerEquipmentQuantityChange(ItemType.Goods, 8864, -1)
                elif GetTalkListEntryResult() == 11:
                    """State 28"""
                    SetEventFlag(11109884, FlagState.On)
                    """State 29"""
                    # goods:8865:Ancient Dragon Prayerbook
                    PlayerEquipmentQuantityChange(ItemType.Goods, 8865, -1)
                """State 31,4"""
                if not GetEventFlag(4207) and not GetEventFlag(4208) and not GetEventFlag(4209):
                    """State 35"""
                    # talk:35109210:"That...is a work of heresy."
                    # talk:35109211:"Its incantations bear no lineage from the Erdtree."
                    # talk:35109212:"..."
                    # talk:35109213:"Very well...I'll take it off your hands."
                    assert t351001100_x30(text3=35109210, mode5=1)
                else:
                    """State 37"""
                    # talk:35109200:"That...is a work of heresy."
                    # talk:35109201:"Its incantations bear no lineage from the Erdtree."
                    # talk:35109202:"..."
                    # talk:35109203:"Very well...I'll take it off your hands."
                    # talk:35109204:"I cannot afford to maintain my innocence any longer. I must dirty my hands to test my faith."
                    # talk:35109205:"Even if it offers only the most meagre of hints, I will do whatever I can to help my master."
                    assert t351001100_x30(text3=35109200, mode5=1)
                """State 32"""
                assert CheckSpecificPersonTalkHasEnded(0)
                continue
            else:
                """State 15"""
                Goto('L0')
            """State 36"""
            # talk:35109000:"This...is a volume of incantation."
            # talk:35109001:"It's good to see your enthusiasm."
            # talk:35109002:"Indeed, I will happily take it off your hands."
            assert t351001100_x30(text3=35109000, mode5=1) and CheckSpecificPersonTalkHasEnded(0)
            continue
        else:
            pass
        """State 39"""
        Label('L0')
        return 0

def t351001100_x75():
    """State 0,1"""
    SetEventFlag(11109886, FlagState.Off)
    SetEventFlag(11109860, FlagState.Off)
    SetEventFlag(11109861, FlagState.Off)
    SetEventFlag(11109862, FlagState.Off)
    SetEventFlag(11109863, FlagState.Off)
    SetEventFlag(11109864, FlagState.Off)
    SetEventFlag(11109865, FlagState.Off)
    SetEventFlag(11109866, FlagState.Off)
    SetEventFlag(11109867, FlagState.Off)
    SetEventFlag(11109868, FlagState.Off)
    SetEventFlag(11109869, FlagState.Off)
    SetEventFlag(11109870, FlagState.Off)
    """State 2"""
    if not GetEventFlag(4207) and not GetEventFlag(4208) and not GetEventFlag(4209):
        pass
    else:
        """State 3"""
        SetEventFlag(11109887, FlagState.Off)
    """State 4"""
    return 0

def t351001100_x76():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6000:"Talk"
        call = t351001100_x0(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                             flag4=6000)
        if call.Done():
            break
        elif GetDistanceToPlayer() < 50 and GetEventFlag(11002733) and not GetEventFlag(11002734) and not GetEventFlag(11009460):
            pass
        """State 3"""
        # talk:35104600:"Master! What ever is the matter?"
        # talk:35104601:"Please, I implore you continue! Continue your reflections, your rhythms!"
        # talk:35104602:"I must be the one to record them!"
        # talk:35104603:"What matters this issue of Radagon, really?"
        # talk:35104604:"The Erdtree, heart of the Golden Order, lies before our very eyes!"
        # talk:35104605:"Why must these qualms come to you now?"
        # talk:35104606:"We were on the very cusp!"
        call = t351001100_x31(text2=35104600, flag9=11002734, mode4=1)
        if call.Done():
            pass
        elif GetEventFlag(11009460):
            """State 1"""
            pass
    """State 4"""
    return 0

