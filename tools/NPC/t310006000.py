# -*- coding: utf-8 -*-
def t310006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t310006000_x7(flag5=3383, flag6=3381, flag7=3382, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton3=6000,
                  flag8=6000, flag9=6001, flag10=6000, flag11=6000, flag12=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1)
    Quit()

def t310006000_1000():
    """State 0,2,3"""
    assert t310006000_x39()
    """State 1"""
    EndMachine(1000)
    Quit()

def t310006000_1001():
    """State 0,2,3"""
    assert t310006000_x40()
    """State 1"""
    EndMachine(1001)
    Quit()

def t310006000_1101():
    """State 0,2,3"""
    assert t310006000_x41()
    """State 1"""
    EndMachine(1101)
    Quit()

def t310006000_1102():
    """State 0,2,3"""
    t310006000_x42()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t310006000_1103():
    """State 0,2,3"""
    assert t310006000_x43()
    """State 1"""
    EndMachine(1103)
    Quit()

def t310006000_2000():
    """State 0,2,3"""
    assert t310006000_x44()
    """State 1"""
    EndMachine(2000)
    Quit()

def t310006000_x0(actionbutton3=_, flag9=6001, flag14=6000, flag15=6000, flag16=6000, flag17=6000, flag8=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag9) or GetEventFlag(flag14) or GetEventFlag(flag15) or GetEventFlag(flag16) or
                GetEventFlag(flag17))
        """State 4"""
        assert not GetEventFlag(flag8)
        """State 2"""
        if (GetEventFlag(flag8) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag9) and not GetEventFlag(flag14) and not GetEventFlag(flag15)
            and not GetEventFlag(flag16) and not GetEventFlag(flag17))):
            pass
        elif CheckActionButtonArea(actionbutton3):
            break
    """State 5"""
    return 0

def t310006000_x1():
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

def t310006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t310006000_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t310006000_x4(action1=23101009):
    """State 0,1"""
    # action:23101009:"She's dead"
    OpenGenericDialog(DialogBoxType.CenterBottom1, action1, DialogResult.Left, DialogBoxStyle.OrnateNoOptions, 1)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    return 0

def t310006000_x5(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t310006000_x21()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t310006000_x1()
    else:
        """State 4,7"""
        call = t310006000_x36()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t310006000_x1()
    """State 9"""
    return 0

def t310006000_x6():
    """State 0,1"""
    assert t310006000_x1()
    """State 2"""
    return 0

def t310006000_x7(flag5=3383, flag6=3381, flag7=3382, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton3=6000,
                  flag8=6000, flag9=6001, flag10=6000, flag11=6000, flag12=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t310006000_x24(flag5=flag5, flag6=flag6, flag7=flag7, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton3=actionbutton3, flag8=flag8, flag9=flag9, flag10=flag10,
                              flag11=flag11, flag12=flag12, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t310006000_x23()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t310006000_x8(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton3=6000, flag8=6000, flag9=6001, flag10=6000,
                  flag11=6000, flag12=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t310006000_x11(actionbutton3=actionbutton3, flag8=flag8, flag9=flag9, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t310006000_x15(val1=val1, z1=z1)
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
        elif GetEventFlag(flag12):
            Goto('L0')
        elif GetEventFlag(flag10) and not GetEventFlag(flag11) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t310006000_x17(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t310006000_x28() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t310006000_x13(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t310006000_x9(val2=10, val3=12):
    """State 0,1"""
    call = t310006000_x19(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t310006000_x5(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t310006000_x10(flag5=3383, val2=10, val3=12):
    """State 0,8"""
    assert t310006000_x38()
    """State 1"""
    if GetEventFlag(flag5):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t310006000_x22()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t310006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t310006000_x11(actionbutton3=6000, flag8=6000, flag9=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t310006000_x12(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t310006000_x0(actionbutton3=actionbutton3, flag9=flag9, flag14=6000, flag15=6000, flag16=6000,
                flag17=6000, flag8=flag8))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t310006000_x12(machine1=_, val6=_):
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

def t310006000_x13(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t310006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t310006000_x14()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t310006000_x29()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t310006000_x14():
    """State 0,1"""
    assert t310006000_x12(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t310006000_x15(val1=5, z1=1):
    """State 0,2"""
    assert t310006000_x25()
    """State 1"""
    call = t310006000_x16()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t310006000_x27()
    """State 4"""
    return 0

def t310006000_x16():
    """State 0,1"""
    assert t310006000_x12(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t310006000_x17(val5=12):
    """State 0,1"""
    call = t310006000_x18()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t310006000_x28()
    """State 3"""
    return 0

def t310006000_x18():
    """State 0,1"""
    assert t310006000_x12(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t310006000_x19(val2=10, val3=12):
    """State 0,5"""
    assert t310006000_x38()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t310006000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t310006000_x30()
    """Unused"""
    """State 6"""
    return 0

def t310006000_x20():
    """State 0,2"""
    call = t310006000_x12(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t310006000_x21():
    """State 0,1"""
    assert t310006000_x12(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t310006000_x22():
    """State 0,1"""
    assert t310006000_x12(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t310006000_x23():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t310006000_x24(flag5=3383, flag6=3381, flag7=3382, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton3=6000,
                   flag8=6000, flag9=6001, flag10=6000, flag11=6000, flag12=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t310006000_x8(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton3=actionbutton3,
                             flag8=flag8, flag9=flag9, flag10=flag10, flag11=flag11, flag12=flag12, z1=z1, z2=z2,
                             z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag5):
            """State 3"""
            Label('L0')
            call = t310006000_x10(flag5=flag5, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag5):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag6) or GetEventFlag(flag7):
            """State 2"""
            call = t310006000_x9(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag5):
                Goto('L0')
            elif not GetEventFlag(flag6) and not GetEventFlag(flag7):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t310006000_x37() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t310006000_x25():
    """State 0,1"""
    assert t310006000_x26()
    """State 2"""
    return 0

def t310006000_x26():
    """State 0,1"""
    assert t310006000_x12(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t310006000_x27():
    """State 0,1"""
    call = t310006000_x12(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t310006000_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t310006000_x28():
    """State 0,1"""
    call = t310006000_x12(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t310006000_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t310006000_x29():
    """State 0,1"""
    call = t310006000_x12(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t310006000_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t310006000_x30():
    """State 0,1"""
    call = t310006000_x12(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t310006000_x6()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t310006000_x31(text4=_, flag13=_, mode6=1):
    """State 0,5"""
    assert t310006000_x2() and CheckSpecificPersonTalkHasEnded(0)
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
    SetEventFlag(flag13, FlagState.On)
    """State 6"""
    return 0

def t310006000_x32(text1=_, mode5=1):
    """State 0,4"""
    assert t310006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode5 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t310006000_x33(text3=_, flag2=_, mode4=1):
    """State 0,5"""
    assert t310006000_x35() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag2, FlagState.On)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t310006000_x34(text2=_, mode3=1):
    """State 0,4"""
    assert t310006000_x35() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 1)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t310006000_x35():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t310006000_x36():
    """State 0,1"""
    assert t310006000_x12(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t310006000_x37():
    """State 0,1"""
    assert t310006000_x1()
    """State 2"""
    return 0

def t310006000_x38():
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

def t310006000_x39():
    """State 0,1"""
    if GetEventFlag(3385):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t310006000_x46()
    elif GetEventFlag(3386):
        """State 4"""
        assert t310006000_x51()
    elif GetEventFlag(3387):
        """State 5"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t310006000_x45()
    elif GetEventFlag(3388):
        """State 6"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t310006000_x58()
    elif GetEventFlag(3389):
        """State 7"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t310006000_x61()
    elif GetEventFlag(3390):
        """State 8"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t310006000_x68()
    elif GetEventFlag(3391):
        """State 9"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t310006000_x69()
    elif GetEventFlag(3392):
        """State 10"""
        assert t310006000_x74()
    else:
        """State 2"""
        pass
    """State 11"""
    return 0

def t310006000_x40():
    """State 0,1"""
    # talk:31080300:"Oh, bless the stars."
    # talk:31080301:"You've chosen to reconsider."
    assert t310006000_x34(text2=31080300, mode3=1)
    """State 2"""
    return 0

def t310006000_x41():
    """State 0,1"""
    if GetEventFlag(3385):
        """State 3"""
        assert t310006000_x53(flag3=1045342700, flag4=1045342701)
    elif GetEventFlag(3387):
        """State 4"""
        assert t310006000_x53(flag3=1039402700, flag4=1039402701)
    elif GetEventFlag(3388):
        """State 5"""
        assert t310006000_x53(flag3=1038412700, flag4=1038412701)
    elif GetEventFlag(3389) or GetEventFlag(3390):
        """State 6"""
        assert t310006000_x53(flag3=1038432700, flag4=1038432701)
    elif GetEventFlag(3391):
        """State 7"""
        assert t310006000_x53(flag3=1036492700, flag4=1036492701)
    elif GetEventFlag(3392):
        """State 8"""
        assert t310006000_x53(flag3=35002700, flag4=35002701)
    else:
        """State 2"""
        pass
    """State 9"""
    return 0

def t310006000_x42():
    """State 0,3"""
    if GetEventFlag(3385):
        """State 4"""
        assert t310006000_x54(flag2=1045349202)
    elif GetEventFlag(3387):
        """State 5"""
        assert t310006000_x54(flag2=1039409202)
    elif GetEventFlag(3388):
        """State 6"""
        assert t310006000_x54(flag2=1038419202)
    elif GetEventFlag(3389) or GetEventFlag(3390):
        """State 7"""
        assert t310006000_x54(flag2=1038439202)
    elif GetEventFlag(3391):
        """State 8"""
        assert t310006000_x54(flag2=1036499202)
    elif GetEventFlag(3392):
        """State 9"""
        assert t310006000_x54(flag2=35009202)
    else:
        """State 2"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 10"""
    return 0

def t310006000_x43():
    """State 0,1"""
    if GetEventFlag(3385):
        """State 2"""
        # talk:31080400:"Father..."
        # talk:31080401:"Please, be safe..."
        assert t310006000_x34(text2=31080400, mode3=1)
    else:
        """State 3"""
        # talk:31080500:"Ahh, the distant light...fades..."
        # talk:31080501:"I'm so sorry, my dears..."
        assert t310006000_x34(text2=31080500, mode3=1)
    """State 4"""
    return 0

def t310006000_x44():
    """State 0"""
    while True:
        """State 1"""
        call = t310006000_x67()
        if call.Done():
            break
        elif (GetEventFlag(3389) and GetEventFlag(1038439206) and not GetEventFlag(1038439207) and GetDistanceToPlayer()
              > 5):
            """State 2"""
            # talk:31001600:"..."
            assert t310006000_x33(text3=31001600, flag2=1038439207, mode4=1)
    """State 3"""
    return 0

def t310006000_x45():
    """State 0,1"""
    if GetEventFlag(1039409206):
        """State 3"""
        assert t310006000_x56()
    else:
        """State 2"""
        assert t310006000_x55()
    """State 4"""
    return 0

def t310006000_x46():
    """State 0,1"""
    if GetEventFlag(1045349205):
        """State 2"""
        if GetEventFlag(1045349207):
            """State 5"""
            assert t310006000_x49()
        else:
            """State 4"""
            assert t310006000_x48()
    else:
        """State 3"""
        assert t310006000_x47()
    """State 6"""
    return 0

def t310006000_x47():
    """State 0,1"""
    # talk:31000100:"Hello? Is somebody there?"
    # talk:31000101:"Might I bend your ear for a moment, please."
    # talk:31000102:"My name is Irina. I've escaped from Castle Morne, to the south."
    # talk:31000103:"The servants there...have rebelled."
    # talk:31000104:"I-I can't be sure what it is; my eyesight's been weak since birth you see..."
    # talk:31000105:"But I swear I heard frightful howling from all over."
    # talk:31000106:"My good father secreted me out the castle,"
    # talk:31000107:"but decided himself to stay. He says it's his duty, as commander."
    assert t310006000_x31(text4=31000100, flag13=1045349205, mode6=1)
    """State 2"""
    return 0

def t310006000_x48():
    """State 0,1"""
    if GetEventFlag(1045349206):
        """State 3"""
        # talk:31000300:"Hello? Is somebody there?"
        # talk:31000301:"Ah, you're the one from before, aren't you?"
        # talk:31000302:"Please, I implore you."
        # talk:31000303:"Would you mind taking a letter to my father, at the castle?"
        # talk:31000304:"My sole wish is that he escape,\neven if his honour should be the price."
        # talk:31000305:"Please...I just need him to be safe..."
        assert t310006000_x32(text1=31000300, mode5=1)
    else:
        """State 2"""
        # talk:31000600:"I...I fear for father's life."
        # talk:31000601:"The servants are full wroth. Filled with hatred for every one of us."
        # talk:31000602:"They've since come for every one of the companions I escaped with.\nThey haven't spared a soul."
        # talk:31000603:"I fear it's no different at Castle Morne..."
        # talk:31000604:"Please, I implore you."
        # talk:31000605:"Would you mind taking a letter to my father, at the castle?"
        # talk:31000606:"My sole wish is that he escape,\neven if his honour should be the price."
        # talk:31000607:"Please...I just want him to be safe..."
        assert t310006000_x32(text1=31000600, mode5=1)
    """State 4"""
    assert t310006000_x50()
    """State 5"""
    return 0

def t310006000_x49():
    """State 0,1"""
    # talk:31000500:"Please, if you wouldn't mind. Deliver the letter to my father at the castle."
    # talk:31000501:"He can be stubborn, but I'm sure he'll come around."
    assert t310006000_x32(text1=31000500, mode5=1)
    """State 2"""
    return 0

def t310006000_x50():
    """State 0,8"""
    ClearPreviousMenuSelection()
    """State 6"""
    ClearTalkListData()
    """State 5"""
    # action:23101000:"Deliver the letter"
    AddTalkListData(1, 23101000, -1)
    # action:23101001:"Refuse"
    AddTalkListData(2, 23101001, -1)
    """State 4"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 7"""
    if GetTalkListEntryResult() == 1:
        """State 1,9"""
        # talk:31000400:"Thank you, dearly."
        # talk:31000401:"Then please, take this."
        assert t310006000_x31(text4=31000400, flag13=1045349207, mode6=1)
        """State 11"""
        # lot:100800:Irina's Letter
        assert t310006000_x3(lot1=100800)
        """State 12"""
        # talk:31000450:"Deliver it to my father, who remains in the castle, if you please."
        assert t310006000_x32(text1=31000450, mode5=1)
    elif GetTalkListEntryResult() == 2:
        """State 2,10"""
        # talk:31000200:"I understand."
        # talk:31000201:"I fear some of the castle's servants are still prowling nearby."
        # talk:31000202:"Do take care on the road. I pray your journey comes to fruition."
        # talk:31000203:"And if you happen to change your mind..."
        # talk:31000204:"Please come to see me again."
        assert t310006000_x31(text4=31000200, flag13=1045349206, mode6=1)
    else:
        """State 3"""
        pass
    """State 13"""
    return 0

def t310006000_x51():
    """State 0,1"""
    SetEventFlag(1045349215, FlagState.On)
    """State 2"""
    # action:23101009:"She's dead"
    assert t310006000_x4(action1=23101009)
    """State 3"""
    return 0

def t310006000_x52():
    """State 0,1"""
    assert GetEventFlag(3403)
    """State 2"""
    # actionbutton:6231:"Examine"
    assert t310006000_x0(actionbutton3=6231, flag9=6001, flag14=6000, flag15=6000, flag16=6000, flag17=6000, flag8=6000)
    """State 3"""
    return 0

def t310006000_x53(flag3=_, flag4=_):
    """State 0,1"""
    if not GetEventFlag(flag3):
        """State 3"""
        # talk:31080000:"Agh!"
        assert t310006000_x33(text3=31080000, flag2=flag3, mode4=1)
    elif not GetEventFlag(flag4):
        """State 4"""
        # talk:31080100:"What's happened to you?"
        # talk:31080101:"Please, you must stop this."
        assert t310006000_x33(text3=31080100, flag2=flag4, mode4=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t310006000_x54(flag2=_):
    """State 0,1"""
    if not GetEventFlag(flag2):
        """State 3"""
        # talk:31080200:"Ah, why on earth?"
        # talk:31080201:"I do not wish to cause anyone harm."
        assert t310006000_x33(text3=31080200, flag2=flag2, mode4=1)
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t310006000_x55():
    """State 0,1"""
    if not GetEventFlag(1039409205):
        """State 2"""
        # talk:31001000:"Hello? Is someone there?"
        # talk:31001001:"My name is Hyetta, and I'm journeying in search of the distant light."
        # talk:31001002:"If I might be so bold as to ask..."
        # talk:31001003:"Would you donate any Shabriri grapes in your possession to me?"
        # talk:31001004:"My eyesight has been weak since birth, you see.\nI can't tell which way I'm supposed to go next."
        # talk:31001005:"But when I eat one of those grapes, I can feel a distant light\nin the back of my eyes."
        # talk:31001006:"It will lead me, to my true duty, as a Finger Maiden."
        assert t310006000_x31(text4=31001000, flag13=1039409205, mode6=1)
    else:
        """State 3"""
        # talk:31001100:"Hello? Is someone there?"
        # talk:31001101:"Would you donate any Shabriri grapes in your possession to me?"
        # talk:31001102:"I'm on a pilgrimage in search of the distant light."
        # talk:31001103:"And when I eat one of those grapes, I can feel the light\nin the back of my eyes."
        assert t310006000_x32(text1=31001100, mode5=1)
    """State 4"""
    # talk:31001200:"Oh, many thanks to you."
    # talk:31001201:"Now I can feel the distant light once more."
    # talk:31001202:"You are most kind, indeed."
    # talk:31001203:"May the blessing of the Fingers be upon you."
    assert t310006000_x57(flag1=1039409206, text1=31001200)
    """State 5"""
    return 0

def t310006000_x56():
    """State 0,1"""
    # talk:31001900:"You are most kind, indeed."
    # talk:31001901:"May the blessing of the Fingers be upon you."
    assert t310006000_x32(text1=31001900, mode5=1)
    """State 2"""
    return 0

def t310006000_x57(flag1=_, text1=_):
    """State 0,1"""
    # goods:1240:Shabriri Grape
    if ComparePlayerInventoryNumber(ItemType.Goods, 1240, CompareType.GreaterOrEqual, 1, False):
        """State 2"""
        ClearPreviousMenuSelection()
        """State 3"""
        ClearTalkListData()
        """State 4"""
        # action:23101004:"Give a Shabriri Grape"
        AddTalkListData(1, 23101004, -1)
        # action:23101005:"Don't give a grape"
        AddTalkListData(2, 23101005, -1)
        """State 5"""
        OpenConversationChoicesMenu(0)
        def WhilePaused():
            RequestAnimation(90310, -1)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 6"""
        if GetTalkListEntryResult() == 1:
            """State 7"""
            SetEventFlag(flag1, FlagState.On)
            """State 8"""
            # goods:1240:Shabriri Grape
            PlayerEquipmentQuantityChange(ItemType.Goods, 1240, -1)
            """State 9"""
            def WhilePaused():
                RequestAnimation(90306, -1)
            assert t310006000_x32(text1=text1, mode5=1)
            """State 10"""
            assert t310006000_x83()
            """State 11"""
            return 0
        else:
            pass
    else:
        pass
    """State 12"""
    return 1

def t310006000_x58():
    """State 0,1"""
    if GetEventFlag(1038419205):
        """State 3"""
        assert t310006000_x60()
    else:
        """State 2"""
        assert t310006000_x59()
    """State 4"""
    return 0

def t310006000_x59():
    """State 0,2"""
    # talk:31001100:"Hello? Is someone there?"
    # talk:31001101:"Would you donate any Shabriri grapes in your possession to me?"
    # talk:31001102:"I'm on a pilgrimage in search of the distant light."
    # talk:31001103:"And when I eat one of those grapes, I can feel the light\nin the back of my eyes."
    assert t310006000_x32(text1=31001100, mode5=1)
    """State 1"""
    SetEventFlag(1038419200, FlagState.On)
    """State 3"""
    # talk:31001300:"You're not like the others who give me grapes, are you..."
    # talk:31001301:"They rest their trembling hands upon me."
    # talk:31001302:"Howling wordlessly, they gently stroke my eyes."
    # talk:31001303:"Their frail fingers, emaciated... Yet still, they give me the grapes."
    # talk:31001304:"But you...seem somehow...firmer."
    assert t310006000_x57(flag1=1038419205, text1=31001300)
    """State 4"""
    return 0

def t310006000_x60():
    """State 0,1"""
    # talk:31002000:"You are most kind, indeed."
    # talk:31002001:"May the blessing of the Fingers be upon you."
    assert t310006000_x32(text1=31002000, mode5=1)
    """State 2"""
    return 0

def t310006000_x61():
    """State 0,1"""
    if GetEventFlag(1038439206):
        """State 2"""
        assert t310006000_x63()
    else:
        """State 3"""
        assert t310006000_x62()
    """State 4"""
    return 0

def t310006000_x62():
    """State 0,1"""
    if GetEventFlag(1038439205):
        """State 3"""
        assert t310006000_x65()
    else:
        """State 2"""
        assert t310006000_x64()
    """State 4"""
    return 0

def t310006000_x63():
    """State 0,1"""
    # talk:31002200:"I apologise. You only did as I asked."
    # talk:31002201:"I'll be fine. Think no more of it."
    assert t310006000_x32(text1=31002200, mode5=1)
    """State 2"""
    return 0

def t310006000_x64():
    """State 0,2"""
    # talk:31001100:"Hello? Is someone there?"
    # talk:31001101:"Would you donate any Shabriri grapes in your possession to me?"
    # talk:31001102:"I'm on a pilgrimage in search of the distant light."
    # talk:31001103:"And when I eat one of those grapes, I can feel the light\nin the back of my eyes."
    assert t310006000_x32(text1=31001100, mode5=1)
    """State 1"""
    SetEventFlag(1038439200, FlagState.On)
    """State 3"""
    # talk:31001400:"Oh, many thanks to you."
    # talk:31001401:"Now I can feel the distant light once more."
    # talk:31001402:"That aside, I wonder what Shabriri grapes really are?"
    # talk:31001403:"Delectably tender and sweet, yet searing..."
    # talk:31001404:"What a sight they must be to behold."
    call = t310006000_x57(flag1=1038439205, text1=31001400)
    if call.Get() == 1:
        pass
    elif call.Done():
        """State 4"""
        assert t310006000_x66()
    """State 5"""
    return 0

def t310006000_x65():
    """State 0,1"""
    # talk:31002100:"I wonder, what are Shabriri grapes?"
    # talk:31002101:"Delectably tender and sweet, yet searing..."
    # talk:31002102:"What a sight they must be to behold."
    assert t310006000_x32(text1=31002100, mode5=1)
    """State 2"""
    assert t310006000_x66()
    """State 3"""
    return 0

def t310006000_x66():
    """State 0,7"""
    ClearPreviousMenuSelection()
    """State 1"""
    ClearTalkListData()
    """State 2"""
    # action:23101002:"They're human eyes"
    AddTalkListData(1, 23101002, -1)
    # action:23101003:"Don't say anything"
    AddTalkListData(2, 23101003, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,8"""
        # talk:31001500:"N-No... That's not possible..."
        # talk:31001501:"Not all of those people... Their own..."
        # talk:31001502:"So those noises I heard were..."
        # talk:31001503:"..."
        # talk:31001504:"<retching>"
        # talk:31001505:"Sorry... I'm alright now."
        # talk:31001506:"Don't mind me..."
        assert t310006000_x31(text4=31001500, flag13=1038439206, mode6=1)
    else:
        """State 6"""
        pass
    """State 9"""
    return 0

def t310006000_x67():
    """State 0,5"""
    SetEventFlag(35009210, FlagState.Off)
    while True:
        """State 3"""
        if GetEventFlag(35009209):
            break
        elif GetEventFlag(3392):
            """State 6"""
            SetEventFlag(35009210, FlagState.Off)
            """State 10"""
            # actionbutton:6000:"Talk"
            # actionbutton:6230:"Touch Hyetta"
            call = t310006000_x75(actionbutton1=6000, actionbutton2=6230)
            if call.Get() == 1:
                """State 4"""
                SetEventFlag(35009210, FlagState.On)
            elif call.Done():
                pass
            elif not GetEventFlag(3392):
                continue
        elif GetEventFlag(3386):
            """State 2,9"""
            call = t310006000_x52()
            if call.Done():
                pass
            elif not GetEventFlag(3386):
                continue
        else:
            """State 1,8"""
            # actionbutton:6000:"Talk"
            call = t310006000_x0(actionbutton3=6000, flag9=6001, flag14=6000, flag15=6000, flag16=6000, flag17=6000,
                                 flag8=6000)
            if call.Done():
                pass
            elif GetEventFlag(3386) or GetEventFlag(3392):
                continue
        """State 11"""
        return 0
    """State 7"""
    Quit()

def t310006000_x68():
    """State 0,1"""
    if not GetEventFlag(1038439209):
        """State 2"""
        # talk:31001700:"Ah, is that you over there?"
        # talk:31001701:"I've gleaned something very important indeed, thanks to you."
        # talk:31001702:"The reason why it was eyes I had to eat."
        # talk:31001703:"The distant light is far and frail."
        # talk:31001704:"So faint it can't be seen by the naked eye."
        # talk:31001705:"But with everyone's eyes together, it appears."
        # talk:31001706:"Finally, it all makes sense."
        # talk:31001707:"I'm certain now. I will be a Finger Maiden."
        assert t310006000_x31(text4=31001700, flag13=1038439209, mode6=1)
    else:
        """State 3"""
        # talk:31002300:"I've gleaned something very important indeed, thanks to you."
        # talk:31002301:"I'm certain now. I will be a Finger Maiden."
        assert t310006000_x32(text1=31002300, mode5=1)
    """State 4"""
    return 0

def t310006000_x69():
    """State 0,1"""
    if GetEventFlag(1036499206):
        """State 3"""
        assert t310006000_x71()
    else:
        """State 2"""
        assert t310006000_x70()
    """State 4"""
    return 0

def t310006000_x70():
    """State 0,1"""
    if not GetEventFlag(1036499205):
        """State 2"""
        # talk:31003000:"Oh hello, is that you over there?"
        # talk:31003001:"Have you ever heard of fingerprint grapes?"
        # talk:31003002:"They're special grapes which only grow on those\nwho've been clasped by the burnt Fingers..."
        # talk:31003003:"I would truly love to try one..."
        # talk:31003004:"The distant light seems far closer than before,"
        # talk:31003005:"But I can't sense a thing from the usual grapes anymore..."
        # talk:31003006:"Please, could you donate a fingerprint grape to me?"
        # talk:31003007:"Without one I don't know, I feel like I might go mad."
        assert t310006000_x31(text4=31003000, flag13=1036499205, mode6=1)
    else:
        """State 3"""
        # talk:31003300:"They're special grapes which only grow on those\nwho've been clasped by the burnt Fingers..."
        # talk:31003301:"Please, could you donate a fingerprint grape to me?"
        # talk:31003302:"Without one I don't know, I feel like I might go mad."
        assert t310006000_x32(text1=31003300, mode5=1)
    """State 4"""
    assert t310006000_x72()
    """State 5"""
    return 0

def t310006000_x71():
    """State 0,1,3"""
    # talk:31003400:"Thank you from the bottom of my heart."
    # talk:31003401:"I'm sure I'll be a Finger Maiden."
    assert t310006000_x32(text1=31003400, mode5=1)
    """State 4"""
    Label('L0')
    return 0
    """Unused"""
    """State 2"""
    assert t310006000_x73()
    Goto('L0')

def t310006000_x72():
    """State 0,1"""
    # goods:8126:Fingerprint Grape
    if ComparePlayerInventoryNumber(ItemType.Goods, 8126, CompareType.GreaterOrEqual, 1, False):
        """State 9"""
        ClearPreviousMenuSelection()
        """State 3"""
        ClearTalkListData()
        """State 5"""
        # action:23101006:"Give a Fingerprint Grape"
        AddTalkListData(1, 23101006, -1)
        # action:23101005:"Don't give a grape"
        AddTalkListData(2, 23101005, -1)
        """State 4"""
        OpenConversationChoicesMenu(0)
        def WhilePaused():
            RequestAnimation(90310, -1)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 6"""
        if GetTalkListEntryResult() == 1:
            """State 2,7"""
            SetEventFlag(1036499206, FlagState.On)
            SetEventFlag(1036499207, FlagState.On)
            """State 8"""
            # goods:8126:Fingerprint Grape
            PlayerEquipmentQuantityChange(ItemType.Goods, 8126, -1)
            """State 11"""
            # talk:31003100:"Oh, Oh!"
            # talk:31003101:"A fingerprint grape, tried and true, what a wondrous thing! A fingerprint grape!"
            # talk:31003102:"Ohh, how sweet, yet, how it burns..."
            # talk:31003103:"Thank you. I've composed myself again."
            # talk:31003104:"May the blessing of the Fingers be upon you."
            def WhilePaused():
                RequestAnimation(90306, -1)
            assert t310006000_x32(text1=31003100, mode5=1)
        else:
            """State 10"""
            pass
    else:
        pass
    """State 12"""
    return 0

def t310006000_x73():
    """State 0,1"""
    # talk:31003200:"Oh, that's right."
    # talk:31003201:"...Might I ask a boon of you?"
    # talk:31003202:"Look after this for me, if you please."
    assert t310006000_x31(text4=31003200, flag13=1036499207, mode6=1)
    """State 2"""
    # lot:100810:[ERROR]Rya's Necklace
    assert t310006000_x3(lot1=100810)
    """State 3"""
    # talk:31003250:"It's been so long, I don't know how I came upon it,\nbut I've been looking for its owner."
    # talk:31003251:"Now I'm to be a Maiden though, it'll never find its way home."
    # talk:31003252:"Which is why I'd like you to have it."
    # talk:31003253:"It must be very, very precious indeed."
    assert t310006000_x32(text1=31003250, mode5=1)
    """State 4"""
    return 0

def t310006000_x74():
    """State 0,3"""
    if GetEventFlag(35009210):
        """State 7"""
        assert t310006000_x80()
    else:
        """State 1"""
        if GetEventFlag(35000500):
            """State 2"""
            if GetEventFlag(35000701):
                """State 6"""
                def WhilePaused():
                    RequestAnimation(90325, -1)
                assert t310006000_x78()
            else:
                """State 5"""
                def WhilePaused():
                    RequestAnimation(90315, -1)
                assert t310006000_x77()
        else:
            """State 4"""
            def WhilePaused():
                RequestAnimation(90315, -1)
            assert t310006000_x76()
    """State 8"""
    return 0

def t310006000_x75(actionbutton1=6000, actionbutton2=6230):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 6"""
        if GetEventFlag(35009206) and not GetEventFlag(35000701):
            """State 2"""
            if (not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled())
                or (not GetEventFlag(35009206) or GetEventFlag(35000701))):
                continue
            # actionbutton:6000:"Talk"
            elif CheckActionButtonArea(actionbutton1):
                pass
            # actionbutton:6230:"Touch Hyetta"
            elif CheckActionButtonArea(actionbutton2):
                break
        else:
            """State 5"""
            if (not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled())
                or (GetEventFlag(35009206) and not GetEventFlag(35000701))):
                continue
            # actionbutton:6000:"Talk"
            elif CheckActionButtonArea(actionbutton1):
                pass
        """State 3,7"""
        return 0
    """State 4,8"""
    return 1

def t310006000_x76():
    """State 0,1"""
    if not GetEventFlag(35009205):
        """State 2"""
        # talk:31004000:"Ah, so you're here as well, are you?"
        # talk:31004001:"...I realised as we've talked."
        # talk:31004002:"I'll be a Maiden, and you... Surely, a Lord."
        # talk:31004003:"Go to the door ahead, after divesting yourself of your possessions."
        # talk:31004004:"It will surely open, and the Three Fingers will welcome you."
        # talk:31004005:"May the flame of chaos find purchase within you."
        assert t310006000_x31(text4=31004000, flag13=35009205, mode6=1)
    else:
        """State 3"""
        # talk:31004100:"Go to the door ahead, after divesting yourself of your possessions."
        # talk:31004101:"It will surely open, and the Three Fingers will welcome you."
        assert t310006000_x32(text1=31004100, mode5=1)
    """State 4"""
    return 0

def t310006000_x77():
    """State 0,1,2"""
    def WhilePaused():
        RequestAnimation(90315, -1)
    assert t310006000_x79()
    """State 3"""
    return 0

def t310006000_x78():
    """State 0,1"""
    if not GetEventFlag(35009208):
        """State 3"""
        # talk:31005300:"..."
        # talk:31005301:"Thank...thank you..."
        # talk:31005302:"I have touched them. The words of the Three Fingers."
        # talk:31005303:"As your maiden, allow me to divine them."
        # talk:31005304:"All that there is came from the One Great."
        # talk:31005305:"Then came fractures, and births, and souls."
        # talk:31005306:"But the Greater Will made a mistake."
        # talk:31005307:"Torment, despair, affliction. Every sin, every curse."
        # talk:31005308:"Every one, born of the mistake."
        # talk:31005309:"And so, what was borrowed must be returned."
        # talk:31005310:"Melt it all away, with the yellow chaos flame."
        # talk:31005311:"Until all is One again."
        assert t310006000_x31(text4=31005300, flag13=35009208, mode6=1)
    else:
        """State 4"""
        # talk:31005400:"Those who gave me grapes howled without words."
        # talk:31005401:"Saying they wished they were never born."
        # talk:31005402:"Become their lord."
        # talk:31005403:"Take their torment, despair. Their affliction. Every sin, every curse."
        # talk:31005404:"And melt it all away. As the Lord of Chaos."
        # talk:31005405:"No more fractures. No more birth..."
        assert t310006000_x31(text4=31005400, flag13=35009209, mode6=1)
        """State 5"""
        # talk:31005450:"..."
        assert t310006000_x34(text2=31005450, mode3=1)
        """State 2"""
        def WhilePaused():
            RequestAnimation(90210, -1)
        assert GetCurrentStateElapsedFrames() > 1
    """State 6"""
    return 0

def t310006000_x79():
    """State 0,1"""
    if not GetEventFlag(35009206):
        """State 2"""
        # talk:31005000:"Ahh, the flame of chaos has nestled within you."
        # talk:31005001:"Could you please rest your hand upon me?"
        # talk:31005002:"Burn me with the flame, to make me your maiden..."
        assert t310006000_x31(text4=31005000, flag13=35009206, mode6=1)
    else:
        """State 3"""
        # talk:31005200:"Could you please rest your hand upon me?"
        # talk:31005201:"Burn me with the flame, to make me your maiden..."
        assert t310006000_x32(text1=31005200, mode5=1)
    """State 4"""
    return 0

def t310006000_x80():
    """State 0,1"""
    SetEventFlag(35002705, FlagState.On)
    SetEventFlag(35002708, FlagState.On)
    def WhilePaused():
        RequestAnimation(90320, -1)
    def ExitPause():
        SetEventFlag(35002705, FlagState.Off)
        SetEventFlag(35002708, FlagState.Off)
    assert t310006000_x81() or (not GetEventFlag(35002705) or not GetEventFlag(35002708))
    """State 2"""
    return 0

def t310006000_x81():
    """State 0,1"""
    assert GetEventFlag(35002706) and GetEventFlag(35002709)
    """State 2"""
    assert t310006000_x82()
    """State 3"""
    return 0

def t310006000_x82():
    """State 0,2"""
    assert GetCurrentStateElapsedTime() > 5
    """State 3"""
    # talk:31005100:"Oh, it burns..."
    # talk:31005101:"My eyes, my eyes, they're melting..."
    # talk:31005102:"Aaargh!"
    # talk:31005103:"..."
    def ExitPause():
        SetEventFlag(35000701, FlagState.On)
        RequestAnimation(90209, -1)
    assert t310006000_x34(text2=31005100, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    SetEventFlag(35000701, FlagState.On)
    """State 4"""
    return 0

def t310006000_x83():
    """State 0,1"""
    if not GetEventFlag(60810):
        """State 2"""
        # gesture:10:As You Wish
        AcquireGesture(10)
        """State 3"""
        SetEventFlag(60810, FlagState.On)
    else:
        pass
    """State 4"""
    return 0

