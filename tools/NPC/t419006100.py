# -*- coding: utf-8 -*-
def t419006100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t419006100_x6(flag3=4463, flag4=4461, flag5=4462, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t419006100_1000():
    """State 0,2,3"""
    assert t419006100_x39()
    """State 1"""
    EndMachine(1000)
    Quit()

def t419006100_2000():
    """State 0,2,3"""
    assert t419006100_x40()
    """State 1"""
    EndMachine(2000)
    Quit()

def t419006100_x0(actionbutton1=6000, flag7=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000, flag6=_):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag7) or GetEventFlag(flag13) or GetEventFlag(flag14) or GetEventFlag(flag15) or
                GetEventFlag(flag16))
        """State 4"""
        assert not GetEventFlag(flag6)
        """State 2"""
        if (GetEventFlag(flag6) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag7) and not GetEventFlag(flag13) and not GetEventFlag(flag14)
            and not GetEventFlag(flag15) and not GetEventFlag(flag16))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t419006100_x1():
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

def t419006100_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t419006100_x3(lot1=106300):
    """State 0,1"""
    # lot:106300:Thiollier's Concoction
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t419006100_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t419006100_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t419006100_x1()
    else:
        """State 4,7"""
        call = t419006100_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t419006100_x1()
    """State 9"""
    return 0

def t419006100_x5():
    """State 0,1"""
    assert t419006100_x1()
    """State 2"""
    return 0

def t419006100_x6(flag3=4463, flag4=4461, flag5=4462, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t419006100_x23(flag3=flag3, flag4=flag4, flag5=flag5, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9,
                              flag10=flag10, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t419006100_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t419006100_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag6=6000, flag7=6001, flag8=6000,
                  flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t419006100_x10(actionbutton1=actionbutton1, flag6=flag6, flag7=flag7, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t419006100_x14(val1=val1, z1=z1)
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
        elif GetEventFlag(flag10):
            Goto('L0')
        elif GetEventFlag(flag8) and not GetEventFlag(flag9) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t419006100_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t419006100_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t419006100_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t419006100_x8(val2=10, val3=12):
    """State 0,1"""
    call = t419006100_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t419006100_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t419006100_x9(flag3=4463, val2=10, val3=12):
    """State 0,8"""
    assert t419006100_x36()
    """State 1"""
    if GetEventFlag(flag3):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t419006100_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t419006100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t419006100_x10(actionbutton1=6000, flag6=6000, flag7=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t419006100_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t419006100_x0(actionbutton1=actionbutton1, flag7=flag7, flag13=6000, flag14=6000, flag15=6000,
                flag16=6000, flag6=flag6))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t419006100_x11(machine1=_, val6=_):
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

def t419006100_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t419006100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t419006100_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t419006100_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t419006100_x13():
    """State 0,1"""
    assert t419006100_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t419006100_x14(val1=5, z1=1):
    """State 0,2"""
    assert t419006100_x24()
    """State 1"""
    call = t419006100_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t419006100_x26()
    """State 4"""
    return 0

def t419006100_x15():
    """State 0,1"""
    assert t419006100_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t419006100_x16(val5=12):
    """State 0,1"""
    call = t419006100_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t419006100_x27()
    """State 3"""
    return 0

def t419006100_x17():
    """State 0,1"""
    assert t419006100_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t419006100_x18(val2=10, val3=12):
    """State 0,5"""
    assert t419006100_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t419006100_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t419006100_x29()
    """Unused"""
    """State 6"""
    return 0

def t419006100_x19():
    """State 0,2"""
    call = t419006100_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t419006100_x20():
    """State 0,1"""
    assert t419006100_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t419006100_x21():
    """State 0,1"""
    assert t419006100_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t419006100_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t419006100_x23(flag3=4463, flag4=4461, flag5=4462, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag6=6000, flag7=6001, flag8=6000, flag9=6000, flag10=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t419006100_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag6=flag6, flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag3):
            """State 3"""
            Label('L0')
            call = t419006100_x9(flag3=flag3, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag4) or GetEventFlag(flag5):
            """State 2"""
            call = t419006100_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag3):
                Goto('L0')
            elif not GetEventFlag(flag4) and not GetEventFlag(flag5):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t419006100_x35() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t419006100_x24():
    """State 0,1"""
    assert t419006100_x25()
    """State 2"""
    return 0

def t419006100_x25():
    """State 0,1"""
    assert t419006100_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t419006100_x26():
    """State 0,1"""
    call = t419006100_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t419006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t419006100_x27():
    """State 0,1"""
    call = t419006100_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t419006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t419006100_x28():
    """State 0,1"""
    call = t419006100_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t419006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t419006100_x29():
    """State 0,1"""
    call = t419006100_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t419006100_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t419006100_x30(text3=_, flag12=_, mode5=1):
    """State 0,5"""
    assert t419006100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode5 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag12, FlagState.On)
    """State 6"""
    return 0

def t419006100_x31(text2=_, mode4=1):
    """State 0,4"""
    assert t419006100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t419006100_x32(text1=_, flag11=_, mode3=1):
    """State 0,5"""
    assert t419006100_x33() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag11, FlagState.On)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 4"""
    if mode3 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t419006100_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t419006100_x34():
    """State 0,1"""
    assert t419006100_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t419006100_x35():
    """State 0,1"""
    assert t419006100_x1()
    """State 2"""
    return 0

def t419006100_x36():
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

def t419006100_x37(action1=_, action2=_):
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    AddTalkListData(1, action1, -1)
    AddTalkListData(2, action2, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,8"""
        return 0
    elif GetTalkListEntryResult() == 2:
        """State 6,9"""
        return 1
    else:
        """State 7,10"""
        return 2

def t419006100_x38(flag1=22002702, flag2=22002703):
    """State 0,1"""
    SetEventFlag(flag2, FlagState.On)
    """State 2"""
    SetEventFlag(flag1, FlagState.Off)
    """State 3"""
    return 0

def t419006100_x39():
    """State 0,1"""
    if not GetEventFlag(4900):
        """State 2,5"""
        if GetEventFlag(4465):
            """State 6,24"""
            assert t419006100_x51()
            """State 7"""
            if not GetEventFlag(4927):
                """State 8,16"""
                SetEventFlag(2048432705, FlagState.Off)
                call = t419006100_x42()
                def WhilePaused():
                    RequestAnimationIf(not GetEventFlag(2048432705), 90300, -1)
                if call.Done():
                    pass
                elif GetEventFlag(2048432706):
                    """State 13,21"""
                    assert t419006100_x2()
            elif not GetEventFlag(2048439207):
                """State 9,17"""
                call = t419006100_x43()
                def WhilePaused():
                    RequestAnimation(90300, -1)
                if call.Done():
                    pass
                elif GetEventFlag(2048432706):
                    """State 14,22"""
                    assert t419006100_x2()
            else:
                """State 10,18"""
                call = t419006100_x44()
                def WhilePaused():
                    RequestAnimation(90300, -1)
                if call.Done():
                    pass
                elif GetEventFlag(2048432706):
                    """State 15,23"""
                    assert t419006100_x2()
        elif GetEventFlag(4466):
            """State 11,19"""
            def WhilePaused():
                RequestAnimation(90305, -1)
            assert t419006100_x45()
        elif GetEventFlag(4467):
            """State 12,20"""
            def WhilePaused():
                RequestAnimation(90310, -1)
            assert t419006100_x46()
    else:
        """State 3"""
        """State 4"""
        pass
    """State 25"""
    return 0

def t419006100_x40():
    """State 0,4"""
    if GetEventFlag(4465) and GetEntityID() > 2048430700:
        """State 1,6"""
        # actionbutton:6000:"Talk"
        assert (t419006100_x0(actionbutton1=6000, flag7=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000,
                flag6=2048432706))
    elif GetEventFlag(4466) and GetEntityID() < 22000700:
        """State 2,7"""
        assert t419006100_x48()
    elif GetEventFlag(4467):
        """State 3,5"""
        # actionbutton:6000:"Talk"
        assert (t419006100_x0(actionbutton1=6000, flag7=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000,
                flag6=6000))
    """State 8"""
    return 0

def t419006100_x41():
    """State 0,1"""
    if True:
        """State 5,4"""
        SetEventFlag(22002701, FlagState.On)
    elif GetEventFlag(22002705):
        """State 3,2"""
        SetEventFlag(22002701, FlagState.Off)
    """State 6"""
    return 0

def t419006100_x42():
    """State 0,1"""
    if not GetEventFlag(2048439206):
        """State 3,9"""
        # talk:119010000:"Oh, hello there."
        # talk:119010001:"Are you the Tarnished?"
        # talk:119010002:"Lady Leda spoke of you."
        # talk:119010003:"Another Tarnished, guided here by Miquella the Kind."
        # talk:119010004:"My name is Thiollier."
        # talk:119010005:"I, too, am Tarnished, and here on Kindly Miquella's account."
        # talk:119010006:"So, well..."
        # talk:119010007:"Here's to new beginnings, I suppose."
        assert t419006100_x30(text3=119010000, flag12=2048439215, mode5=1)
        """State 7"""
        SetEventFlag(2048439206, FlagState.On)
    else:
        """State 4,2"""
        if not GetEventFlag(2048439216):
            """State 5,10"""
            # talk:119020000:"Um, I'm sorry..."
            # talk:119020001:"But, well, I'm not much good at anything, is all."
            # talk:119020002:"I'm as weak as a kitten and thick as two planks."
            # talk:119020003:"I've always been this way...since the very day I was born."
            # talk:119020004:"I'm afraid the only thing I’m proficient in is...is poison..."
            # talk:119020005:"Sorry..."
            assert t419006100_x30(text3=119020000, flag12=2048439216, mode5=1)
        else:
            """State 6,11"""
            # talk:119021000:"So, um, what can I help you with?"
            assert t419006100_x30(text3=119021000, flag12=2048439219, mode5=1)
        """State 8"""
        assert t419006100_x47()
    """State 12"""
    return 0

def t419006100_x43():
    """State 0,1"""
    if not GetEventFlag(2048439228):
        """State 2,4"""
        if not GetEventFlag(2048439206):
            """State 5,7"""
            if not GetEventFlag(2048439225):
                """State 8,16"""
                # talk:119045000:"Oh, hello there."
                # talk:119045001:"Are you the Tarnished?"
                # talk:119045002:"Lady Leda spoke of you."
                # talk:119045003:"Another Tarnished, guided here by Miquella the Kind."
                # talk:119045004:"My name is Thiollier."
                # talk:119045005:"I, too, am Tarnished, and here on Kindly Miquella's account."
                # talk:119045006:"Oh, umm..."
                # talk:119045007:"Are you not affected? Even with the spell broken?"
                assert t419006100_x30(text3=119045000, flag12=2048439225, mode5=1)
            else:
                """State 9,18"""
                # talk:119046000:"I'm feeling rather lost. Haunted by memories."
                # talk:119046001:"Of St. Trina. Her visage. Her scent. The lure of velvety sleep."
                # talk:119046002:"Would Kindly Miquella chasten me?"
                # talk:119046003:"For falling for St. Trina, while knowing that she was the discarded half?"
                # talk:119046004:"The problem is...I simply cannot help it."
                # talk:119046005:"I would sacrifice everything, just to gaze upon her, one last time."
                assert t419006100_x30(text3=119046000, flag12=2048439232, mode5=1)
                """State 10"""
                SetEventFlag(2048439206, FlagState.On)
                """State 15"""
                SetEventFlag(2048439213, FlagState.On)
                """State 17"""
                assert t419006100_x47()
        else:
            """State 6,11"""
            if not GetEventFlag(2048439225) and not GetEventFlag(2048439226):
                """State 12,19"""
                # talk:119040000:"Oh, umm..."
                # talk:119040001:"Are you not affected? Even with the spell broken?"
                # talk:119040002:"I'm feeling rather lost. Haunted by memories."
                # talk:119040003:"Of St. Trina. Her visage. Her scent. The lure of velvety sleep."
                # talk:119040004:"Would Kindly Miquella chasten me?"
                # talk:119040005:"For falling for St. Trina, while knowing that she was the discarded half?"
                # talk:119040006:"The problem is...I simply cannot help it."
                # talk:119040007:"I would sacrifice everything, just to gaze upon her, one last time."
                assert t419006100_x30(text3=119040000, flag12=2048439226, mode5=1)
                """State 14"""
                SetEventFlag(2048439213, FlagState.On)
            else:
                """State 13,20"""
                # talk:119041000:"I'm feeling rather lost. Haunted by memories."
                # talk:119041001:"Of St. Trina."
                assert t419006100_x30(text3=119041000, flag12=2048439229, mode5=1)
            """State 21"""
            assert t419006100_x47()
    else:
        """State 3,22"""
        # talk:119061000:"I will make the journey."
        # talk:119061001:"To the southern coast, as you say. To venture into the depths of the fissure."
        assert t419006100_x30(text3=119061000, flag12=2048439230, mode5=1)
        """State 23"""
        assert t419006100_x47()
    """State 24"""
    return 0

def t419006100_x44():
    """State 0,1"""
    if not GetEventFlag(2048439235):
        """State 2,5"""
        # talk:119050000:"Umm, oh..."
        # talk:119050001:"I had something I wish to tell you."
        # talk:119050002:"I'm heading south."
        # talk:119050003:"I've recalled something that Sir Moore said."
        # talk:119050004:"He discovered deep-purple water lilies blooming on the southern shore."
        # talk:119050005:"That must be where St. Trina was left to wither away."
        assert t419006100_x30(text3=119050000, flag12=2048439235, mode5=1)
        """State 3"""
        SetEventFlag(2048439205, FlagState.On)
    else:
        """State 4,6"""
        # talk:119051000:"I'm heading south."
        # talk:119051001:"To the shore Sir Moore mentioned."
        assert t419006100_x30(text3=119051000, flag12=2048439236, mode5=1)
    """State 7"""
    assert t419006100_x47()
    """State 8"""
    return 0

def t419006100_x45():
    """State 0,1"""
    if not GetEventFlag(22009218):
        """State 4,2"""
        if GetEventFlag(22009207):
            """State 5,27"""
            # talk:119080000:"Ah, hello."
            # talk:119080001:"Thank you for your help."
            # talk:119080002:"Without it, I wouldn't have seen St. Trina again."
            # talk:119080003:"I'm drifting off in the sea of her poison."
            # talk:119080004:"Soon, I will hear her voice."
            # talk:119080005:"Let me be. I won't be long."
            assert t419006100_x31(text2=119080000, mode4=1)
        else:
            """State 6,3"""
            if GetEventFlag(2048439228):
                """State 8,28"""
                # talk:119081000:"Ah, hello."
                # talk:119081001:"Thank you. It was all just as you said."
                # talk:119081002:"To think, without your guidance, I wouldn't have seen St. Trina again."
                # talk:119081003:"I'm drifting off in the sea of her poison."
                # talk:119081004:"Soon, I will hear her voice."
                # talk:119081005:"Let me be. I won't be long."
                assert t419006100_x31(text2=119081000, mode4=1)
            else:
                """State 9,29"""
                # talk:119082000:"Ahh, then you, too, must have paid a visit..."
                # talk:119082001:"To St. Trina's garden of deepest purple."
                # talk:119082002:"I'm drifting off in the sea of her poison."
                # talk:119082003:"Soon, I will hear her voice."
                # talk:119082004:"Let me be. I won't be long."
                assert t419006100_x31(text2=119082000, mode4=1)
        """State 7"""
        SetEventFlag(22009218, FlagState.On)
    else:
        """State 10,11"""
        if not GetEventFlag(22009221):
            """State 12,14"""
            if GetEventFlag(22009227):
                """State 16,30"""
                # talk:119096000:"Please. Leave me alone."
                assert t419006100_x30(text3=119096000, flag12=22009228, mode5=1)
            else:
                """State 15,17"""
                if not GetEventFlag(22009219):
                    """State 18,31"""
                    # talk:119090000:"Oh, I almost forgot."
                    # talk:119090001:"You mustn't follow my example."
                    # talk:119090002:"St. Trina's poison would plunge you into an eternal slumber."
                    # talk:119090003:"It must be me, and only me."
                    assert t419006100_x30(text3=119090000, flag12=22009219, mode5=1)
                else:
                    """State 19,32"""
                    # talk:119091000:"I am gone, adrift in sleep."
                    # talk:119091001:"So that I may hear St. Trina's lost voice."
                    # talk:119091002:"Let me be. I won't be long."
                    assert t419006100_x30(text3=119091000, flag12=22009224, mode5=1)
            """State 20"""
            if GetEventFlag(22009265):
                """State 21,33"""
                assert t419006100_x49()
            else:
                """State 22"""
                pass
        else:
            """State 13,23"""
            if not GetEventFlag(22009222):
                """State 24,34"""
                # talk:119101000:"Never utter these cruel untruths to me again..."
                assert t419006100_x30(text3=119101000, flag12=22009225, mode5=1)
                """State 35"""
                assert t419006100_x49()
            else:
                """State 25,36"""
                # talk:119111000:"I will never forgive you."
                assert t419006100_x30(text3=119111000, flag12=22009223, mode5=1)
                """State 26"""
                SetEventFlag(22009208, FlagState.On)
    """State 37"""
    return 0

def t419006100_x46():
    """State 0,1"""
    if not GetEventFlag(22009231):
        """State 2,4"""
        if not GetEventFlag(22009235):
            """State 5,10"""
            # talk:119120000:"Ah, you..."
            # talk:119120001:"I was no good to anyone, beginning to end."
            # talk:119120002:"Weak as a kitten and thick as two planks."
            # talk:119120003:"I suppose dying in disgrace is fitting, in a way..."
            # talk:119120004:"Ha...ha..."
            # talk:119120005:"Tell me, please."
            # talk:119120006:"Assuming you spoke the truth back then..."
            # talk:119120007:"What did St. Trina tell you?"
            assert t419006100_x30(text3=119120000, flag12=22009235, mode5=1)
        else:
            """State 6,12"""
            # talk:119121000:"Tell me, please."
            # talk:119121001:"Assuming you spoke the truth back then..."
            # talk:119121002:"What did St. Trina tell you?"
            assert t419006100_x30(text3=119121000, flag12=22009236, mode5=1)
        """State 11"""
        assert t419006100_x50()
    else:
        """State 3,7"""
        if not GetEventFlag(22009233):
            """State 8,13"""
            # talk:119131000:"St. Trina, let me hear your voice."
            # talk:119131001:"In my everlasting slumber..."
            assert t419006100_x30(text3=119131000, flag12=22009238, mode5=1)
        else:
            """State 9,14"""
            # talk:119132000:"...A-Ah..."
            assert t419006100_x30(text3=119132000, flag12=22009239, mode5=1)
    """State 15"""
    return 0

def t419006100_x47():
    """State 0,13"""
    SetEventFlag(2048432709, FlagState.Off)
    """State 26"""
    ClearPreviousMenuSelection()
    while True:
        """State 4"""
        ClearTalkListData()
        """State 3"""
        # action:24191000:"Purchase"
        AddTalkListData(1, 24191000, -1)
        # action:24191001:"Sell"
        AddTalkListData(2, 24191001, -1)
        # goods:2008019:Black Syrup
        # action:24191002:"Give black syrup"
        AddTalkListDataIf(not GetEventFlag(2048439223) and ComparePlayerInventoryNumber(ItemType.Goods, 2008019, CompareType.Greater, 0, False),
                          3, 24191002, -1)
        # action:24191003:"Ask about black syrup"
        AddTalkListDataIf(GetEventFlag(2048439223) and not GetEventFlag(2048439222), 4, 24191003, -1)
        # action:24191004:"I'm weary of life"
        AddTalkListDataIf(GetEventFlag(2048439222) and not GetEventFlag(2048439218) and not GetEventFlag(2048439217),
                          5, 24191004, -1)
        # action:24191005:"Tell him St. Trina's whereabouts"
        AddTalkListDataIf(not GetEventFlag(2048439228) and GetEventFlag(22009255) and (not GetEventFlag(2048439207) and GetEventFlag(4927)),
                          6, 24191005, -1)
        # action:24191006:"Leave"
        AddTalkListData(7, 24191006, -1)
        """State 2"""
        ShowShopMessage(TalkOptionsType.Regular)
        """State 1"""
        if GetTalkListEntryResult() == 1:
            """State 5,12"""
            OpenRegularShop(102270, 102289)
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 14"""
            if DidYouDoSomethingInTheMenu(0):
                """State 15,17"""
                SetEventFlag(2048432709, FlagState.On)
                """State 25"""
                ClearTalkActionState()
                continue
            else:
                """State 16"""
                continue
        elif GetTalkListEntryResult() == 2:
            """State 6,18"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            continue
        elif GetTalkListEntryResult() == 3:
            """State 7,28"""
            # talk:119025000:"Oh, what's this!"
            # talk:119025001:"I have to say, Sir Moore has an awfully sharp eye, doesn't he."
            # talk:119025002:"It's wonderful. This ebony, as lustrous as the night sky unending."
            # talk:119025003:"I don't think I could ever thank him enough..."
            # talk:119025004:"But I'll have to think of something..."
            assert t419006100_x30(text3=119025000, flag12=2048439223, mode5=1)
            """State 24"""
            # goods:2008019:Black Syrup
            PlayerEquipmentQuantityChange(ItemType.Goods, 2008019, -1)
            continue
        elif GetTalkListEntryResult() == 4:
            """State 8,29"""
            # talk:119026000:"Ahh, forgive me."
            # talk:119026001:"You too deserve your share of the reward."
            # talk:119026002:"I'll mix up something special."
            # talk:119026003:"If you find yourself...weary of the weight of this life, then just give me the word."
            # talk:119026004:"Sleep is a balm, and eternal sleep...is an elixir."
            assert t419006100_x30(text3=119026000, flag12=2048439222, mode5=1)
            continue
        elif GetTalkListEntryResult() == 5:
            """State 9,30"""
            # talk:119030000:"Is that so?"
            # talk:119030001:"Then take this."
            # talk:119030002:"This concoction can coax even the oldest of dragons to sleep."
            # talk:119030003:"For you, it will grant the sweetest slumber..."
            # talk:119030004:"...for all eternity."
            assert t419006100_x30(text3=119030000, flag12=2048439218, mode5=1)
            """State 19"""
            SetEventFlag(2048439217, FlagState.On)
            """State 31"""
            # lot:106300:Thiollier's Concoction
            call = t419006100_x3(lot1=106300)
            if call.Done():
                pass
            elif GetCurrentStateElapsedTime() > 0.5:
                """State 27"""
                SetEventFlag(2048432705, FlagState.On)
                assert not IsMenuOpen(MenuType.Bonfire)
        elif GetTalkListEntryResult() == 6:
            """State 10,32"""
            # talk:119060000:"Are...are you certain of this?"
            # talk:119060001:"Is this all a plot to make a mockery of me?"
            # talk:119060002:"..."
            # talk:119060003:"Oh, heavens, what am I saying. Forgive me."
            # talk:119060004:"You deserve my deepest gratitude."
            # talk:119060005:"I will make the journey."
            # talk:119060006:"To the southern coast, as you say. To venture into the depths of the fissure."
            assert t419006100_x30(text3=119060000, flag12=2048439228, mode5=1)
            """State 20"""
            SetEventFlag(2048439205, FlagState.On)
        elif GetTalkListEntryResult() == 0 or GetTalkListEntryResult() == 7:
            """State 11,21"""
            if GetEventFlag(2048432709):
                """State 22,33"""
                # talk:119022000:"Um..."
                # talk:119022001:"Just give me the word if you need any more poison."
                assert t419006100_x30(text3=119022000, flag12=2048439233, mode5=1)
            else:
                """State 23"""
                pass
        """State 34"""
        return 0

def t419006100_x48():
    """State 0"""
    while True:
        """State 15"""
        assert t419006100_x41()
        """State 11"""
        # actionbutton:6000:"Talk"
        call = t419006100_x0(actionbutton1=6000, flag7=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000,
                             flag6=22002701)
        if call.Done():
            break
        elif (not GetEventFlag(22009206) and not GetEventFlag(22002702) and not GetEventFlag(22002703) and GetDistanceToPlayer()
              < 30 and not GetEventFlag(22009222) and not GetEventFlag(22002705)):
            pass
        elif (not GetEventFlag(22009206) and GetEventFlag(22002702) and not GetEventFlag(22002703) and CheckSpecificPersonTalkHasEnded(0)
              and not GetEventFlag(22009222)):
            Goto('L0')
        """State 1,3"""
        SetEventFlag(22002702, FlagState.On)
        """State 4"""
        if not GetEventFlag(22009212) and not GetEventFlag(22009215):
            """State 5,13"""
            # talk:119070000:"St. Trina..."
            # talk:119070001:"Oh, St. Trina..."
            # talk:119070002:"What velvety ambrosia is this?"
            # talk:119070003:"Your poison, and the sweet sleep that follows."
            # talk:119070004:"Oh, please, let me hear your voice..."
            assert t419006100_x32(text1=119070000, flag11=22009215, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
        else:
            """State 6,8"""
            if GetEventFlag(22009212) and not GetEventFlag(22009227):
                """State 9,14"""
                # talk:119095000:"St. Trina."
                # talk:119095001:"Why won't you share your voice with me?"
                # talk:119095002:"Ahh, grant me more of your poison."
                # talk:119095003:"That I might drift further into sleep."
                # talk:119095004:"Perhaps then you'll grace me with your voice?"
                assert t419006100_x32(text1=119095000, flag11=22009227, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
            else:
                """State 10"""
                pass
        """State 7"""
        SetEventFlag(22002705, FlagState.On)
        continue
        """State 2"""
        Label('L0')
        """State 12"""
        assert t419006100_x38(flag1=22002702, flag2=22002703)
    """State 16"""
    return 0

def t419006100_x49():
    """State 0,8"""
    # action:24190004:"Pass on St. Trina's words"
    # action:24190005:"Leave"
    call = t419006100_x37(action1=24190004, action2=24190005)
    if call.Get() == 0:
        """State 1,4"""
        if not GetEventFlag(22009221):
            """State 5,9"""
            # talk:119100000:"I'll thank you not to lie to me."
            # talk:119100001:"I am the chosen, not you."
            # talk:119100002:"Only I can doze off in the sea of St. Trina."
            # talk:119100003:"Why would you hear her voice, when I cannot?"
            # talk:119100004:"If you should utter these cruel untruths to me again I..."
            # talk:119100005:"I won't be held responsible for my actions..."
            assert t419006100_x30(text3=119100000, flag12=22009221, mode5=1)
        else:
            """State 6,10"""
            # talk:119110000:"Please, enough."
            # talk:119110001:"I cannot believe your cheek."
            # talk:119110002:"And I will stand for it no longer!"
            assert t419006100_x30(text3=119110000, flag12=22009222, mode5=1)
            """State 7"""
            SetEventFlag(22009208, FlagState.On)
    elif call.Get() == 1:
        """State 2"""
        pass
    elif call.Get() == 2:
        """State 3"""
        pass
    """State 11"""
    return 0

def t419006100_x50():
    """State 0,5"""
    # action:24190008:"Pass on St. Trina's words"
    # action:24190009:"Leave"
    call = t419006100_x37(action1=24190008, action2=24190009)
    if call.Get() == 0:
        """State 1,6"""
        # talk:119130000:"Ahh, you are a wretched, wretched soul..."
        # talk:119130001:"A nightmare, come to plague me."
        # talk:119130002:"Such a thing...couldn't possibly be..."
        # talk:119130003:"Could it? St. Trina."
        # talk:119130004:"Please, let me hear your voice."
        # talk:119130005:"In my everlasting slumber..."
        assert t419006100_x30(text3=119130000, flag12=22009237, mode5=1)
        """State 4"""
        SetEventFlag(22009232, FlagState.On)
    elif call.Get() == 1:
        """State 2"""
        pass
    elif call.Get() == 2:
        """State 3"""
        pass
    """State 7"""
    return 0

def t419006100_x51():
    """State 0,1"""
    SetEventFlag(2045429330, FlagState.On)
    """State 2"""
    if GetEventFlag(2048439217):
        """State 3,6"""
        SetEventFlag(2045429331, FlagState.On)
    else:
        """State 4,5"""
        SetEventFlag(2045429331, FlagState.Off)
    """State 7"""
    return 0

