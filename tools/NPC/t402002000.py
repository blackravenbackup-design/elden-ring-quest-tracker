# -*- coding: utf-8 -*-
def t402002000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t402002000_x6(flag15=4483, flag16=4481, flag17=4482, val1=5, val2=30, val3=35, val4=30, val5=35, actionbutton1=6000,
                  flag18=6000, flag19=6001, flag20=6000, flag21=6000, flag22=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode2=1, mode3=1)
    Quit()

def t402002000_1000():
    """State 0,2,3"""
    assert t402002000_x39()
    """State 1"""
    EndMachine(1000)
    Quit()

def t402002000_1101():
    """State 0,2,3"""
    assert t402002000_x40()
    """State 1"""
    EndMachine(1101)
    Quit()

def t402002000_2000():
    """State 0,2,3"""
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    assert t402002000_x52()
    """State 1"""
    EndMachine(2000)
    Quit()

def t402002000_x0(actionbutton1=6000, flag19=6001, flag24=6000, flag25=6000, flag26=6000, flag27=6000, flag18=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag19) or GetEventFlag(flag24) or GetEventFlag(flag25) or GetEventFlag(flag26) or
                GetEventFlag(flag27))
        """State 4"""
        assert not GetEventFlag(flag18)
        """State 2"""
        if (GetEventFlag(flag18) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag19) and not GetEventFlag(flag24) and not GetEventFlag(flag25)
            and not GetEventFlag(flag26) and not GetEventFlag(flag27))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t402002000_x1():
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

def t402002000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t402002000_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t402002000_x4(val2=30, val3=35):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t402002000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t402002000_x1()
    else:
        """State 4,7"""
        call = t402002000_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t402002000_x1()
    """State 9"""
    return 0

def t402002000_x5():
    """State 0,1"""
    assert t402002000_x1()
    """State 2"""
    return 0

def t402002000_x6(flag15=4483, flag16=4481, flag17=4482, val1=5, val2=30, val3=35, val4=30, val5=35, actionbutton1=6000,
                  flag18=6000, flag19=6001, flag20=6000, flag21=6000, flag22=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode2=1, mode3=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t402002000_x23(flag15=flag15, flag16=flag16, flag17=flag17, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag18=flag18, flag19=flag19, flag20=flag20,
                              flag21=flag21, flag22=flag22, z1=z1, z2=z2, z3=z3, z4=z4, mode2=mode2, mode3=mode3)
        assert IsClientPlayer()
        """State 1"""
        call = t402002000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t402002000_x7(val1=5, val2=30, val3=35, val4=30, val5=35, actionbutton1=6000, flag18=6000, flag19=6001, flag20=6000,
                  flag21=6000, flag22=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode2=1, mode3=1):
    """State 0"""
    while True:
        """State 2"""
        call = t402002000_x10(actionbutton1=actionbutton1, flag18=flag18, flag19=flag19, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t402002000_x14(val1=val1, z1=z1)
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
        elif GetEventFlag(flag22):
            Goto('L0')
        elif GetEventFlag(flag20) and not GetEventFlag(flag21) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t402002000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t402002000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t402002000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t402002000_x8(val2=30, val3=35):
    """State 0,1"""
    call = t402002000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t402002000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t402002000_x9(flag15=4483, val2=30, val3=35):
    """State 0,8"""
    assert t402002000_x35()
    """State 1"""
    if GetEventFlag(flag15):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t402002000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t402002000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t402002000_x10(actionbutton1=6000, flag18=6000, flag19=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t402002000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t402002000_x0(actionbutton1=actionbutton1, flag19=flag19, flag24=6000, flag25=6000, flag26=6000,
                flag27=6000, flag18=flag18))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t402002000_x11(machine1=_, val6=_):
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

def t402002000_x12(val2=30, val3=35):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t402002000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t402002000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t402002000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t402002000_x13():
    """State 0,1"""
    assert t402002000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t402002000_x14(val1=5, z1=1):
    """State 0,2"""
    assert t402002000_x24()
    """State 1"""
    call = t402002000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t402002000_x26()
    """State 4"""
    return 0

def t402002000_x15():
    """State 0,1"""
    assert t402002000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t402002000_x16(val5=35):
    """State 0,1"""
    call = t402002000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t402002000_x27()
    """State 3"""
    return 0

def t402002000_x17():
    """State 0,1"""
    assert t402002000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t402002000_x18(val2=30, val3=35):
    """State 0,5"""
    assert t402002000_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t402002000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t402002000_x29()
    """Unused"""
    """State 6"""
    return 0

def t402002000_x19():
    """State 0,2"""
    call = t402002000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t402002000_x20():
    """State 0,1"""
    assert t402002000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t402002000_x21():
    """State 0,1"""
    assert t402002000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t402002000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t402002000_x23(flag15=4483, flag16=4481, flag17=4482, val1=5, val2=30, val3=35, val4=30, val5=35, actionbutton1=6000,
                   flag18=6000, flag19=6001, flag20=6000, flag21=6000, flag22=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode2=1, mode3=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t402002000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag18=flag18, flag19=flag19, flag20=flag20, flag21=flag21, flag22=flag22, z1=z1,
                             z2=z2, z3=z3, z4=z4, mode2=mode2, mode3=mode3)
        if CheckSelfDeath() or GetEventFlag(flag15):
            """State 3"""
            Label('L0')
            call = t402002000_x9(flag15=flag15, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag15):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag16) or GetEventFlag(flag17):
            """State 2"""
            call = t402002000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag15):
                Goto('L0')
            elif not GetEventFlag(flag16) and not GetEventFlag(flag17):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t402002000_x34() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t402002000_x24():
    """State 0,1"""
    assert t402002000_x25()
    """State 2"""
    return 0

def t402002000_x25():
    """State 0,1"""
    assert t402002000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t402002000_x26():
    """State 0,1"""
    call = t402002000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t402002000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t402002000_x27():
    """State 0,1"""
    call = t402002000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t402002000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t402002000_x28():
    """State 0,1"""
    call = t402002000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t402002000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t402002000_x29():
    """State 0,1"""
    call = t402002000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t402002000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t402002000_x30(text4=_, flag23=_, mode5=1):
    """State 0,5"""
    assert t402002000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode5 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag23, FlagState.On)
    """State 6"""
    return 0

def t402002000_x31(text1=_, mode4=1):
    """State 0,4"""
    assert t402002000_x32() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t402002000_x32():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t402002000_x33():
    """State 0,1"""
    assert t402002000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t402002000_x34():
    """State 0,1"""
    assert t402002000_x1()
    """State 2"""
    return 0

def t402002000_x35():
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

def t402002000_x36(flag11=20009289, flag12=20002716, flag13=20002717, mode1=0, flag14=20002723, text3=102029000):
    """State 0"""
    while True:
        """State 5"""
        # actionbutton:6000:"Talk"
        call = t402002000_x0(actionbutton1=6000, flag19=6001, flag24=6000, flag25=6000, flag26=6000, flag27=6000,
                             flag18=6000)
        if call.Done():
            break
        elif (not GetEventFlag(flag11) and not GetEventFlag(flag12) and not GetEventFlag(flag13) and GetDistanceToPlayer()
              < mode1):
            """State 1"""
            pass
        elif not GetEventFlag(flag11) and not GetEventFlag(flag12) and not GetEventFlag(flag13) and GetEventFlag(flag14):
            """State 3"""
            pass
        elif not GetEventFlag(flag11) and GetEventFlag(flag12) and not GetEventFlag(flag13) and CheckSpecificPersonTalkHasEnded(0):
            """State 4,7"""
            assert t402002000_x38(flag2=flag12, flag3=flag13)
            continue
        """State 2,6"""
        assert t402002000_x37(flag2=flag12, text1=text3)
    """State 8"""
    return 0

def t402002000_x37(flag2=_, text1=_):
    """State 0,1"""
    SetEventFlag(flag2, FlagState.On)
    """State 2"""
    assert t402002000_x31(text1=text1, mode4=1)
    """State 3"""
    return 0

def t402002000_x38(flag2=_, flag3=_):
    """State 0,1"""
    SetEventFlag(flag3, FlagState.On)
    """State 2"""
    SetEventFlag(flag2, FlagState.Off)
    """State 3"""
    return 0

def t402002000_x39():
    """State 0,14"""
    SetEventFlag(20009299, FlagState.Off)
    """State 15"""
    SetEventFlag(20009284, FlagState.Off)
    """State 1"""
    if not GetEventFlag(20009286):
        """State 5,2,16"""
        assert t402002000_x41()
    else:
        """State 6,12"""
        SetEventFlag(20002718, FlagState.Off)
        """State 7"""
        if not GetEventFlag(20009291) and not GetEventFlag(20009290):
            """State 3,10"""
            SetEventFlag(20002736, FlagState.On)
            """State 17"""
            GiveSpEffectToSelf(9625)
            def WhilePaused():
                RequestAnimation(20020, -1)
            assert t402002000_x44()
        elif GetEventFlag(20009291) and not GetEventFlag(20009290):
            """State 8,13"""
            SetEventFlag(20002738, FlagState.Off)
            """State 9"""
            SetEventFlag(20002736, FlagState.On)
            """State 19"""
            GiveSpEffectToSelf(9625)
            def WhilePaused():
                RequestAnimation(20020, -1)
            assert t402002000_x45()
        else:
            """State 4,18"""
            assert t402002000_x48()
            Goto('L0')
        """State 11"""
        SetEventFlag(20002736, FlagState.Off)
    """State 20"""
    Label('L0')
    return 0

def t402002000_x40():
    """State 0,7"""
    SetEventFlag(20009284, FlagState.On)
    """State 8"""
    SetEventFlag(20002748, FlagState.On)
    """State 1"""
    if not GetEventFlag(20000800):
        """State 3,10"""
        assert t402002000_x50()
    elif GetEventFlag(20009286):
        """State 4,11"""
        Label('L0')
        def WhilePaused():
            RequestAnimation(20020, -1)
        assert t402002000_x51()
    elif GetEventFlag(20002747):
        """State 6"""
        Goto('L0')
    else:
        """State 2"""
        """State 5"""
        pass
    """State 9"""
    SetEventFlag(20002748, FlagState.Off)
    """State 12"""
    return 0

def t402002000_x41():
    """State 0,1"""
    if not GetEventFlag(20000800):
        """State 2,15"""
        if GetEventFlag(21010800):
            """State 17,23"""
            # talk:102029000:"..."
            def WhilePaused():
                RequestAnimation(20030, -1)
            assert t402002000_x30(text4=102029000, flag23=20009283, mode5=1)
        else:
            """State 16,19"""
            assert t402002000_x42()
    else:
        """State 3,10"""
        if GetEventFlag(21010800):
            """State 11,21"""
            # talk:102029000:"..."
            def WhilePaused():
                RequestAnimation(20030, -1)
            assert t402002000_x30(text4=102029000, flag23=20009283, mode5=1)
        else:
            """State 12,5"""
            # protector:5290000:Divine Beast Head
            if DoesPlayerHaveItemEquipped(ItemType.Protector, 5290000):
                """State 7,13"""
                SetEventFlag(20002747, FlagState.On)
            elif GetEventFlag(20002747):
                """State 14"""
                pass
            else:
                """State 6,8"""
                SetEventFlag(20002716, FlagState.On)
                """State 20"""
                # talk:102059000:"...A-Ah..."
                def WhilePaused():
                    RequestAnimation(20030, -1)
                assert t402002000_x30(text4=102059000, flag23=20009259, mode5=1)
                Goto('L0')
            """State 22"""
            assert t402002000_x57()
            """State 18"""
            # talk:102060001:"...O-Oh?"
            # talk:102060002:"Ah, such a joy to smell this scent again..."
            # talk:102060003:"Does a sculpted keeper stand before me?"
            # talk:102060004:"Ohh!"
            # talk:102060005:"As I felt the sacred beast's essence fade, a great anxiety welled up within."
            # talk:102060006:"Forgive this old woman her foolish fears!"
            # talk:102060007:"Tis such a relief, I cannot express."
            # talk:102060008:"After an eternity of the mind, our voices have at last reached the heavens."
            # talk:102060009:"As evinced by thy gracious arrival."
            # talk:102060010:"Ohh! Ohhh!"
            # talk:102060011:"A-A-Ah, Ohhh!"
            def WhilePaused():
                RequestAnimation(20020, -1)
            assert t402002000_x30(text4=102060001, flag23=20009258, mode5=1)
            """State 4"""
            SetEventFlag(20009286, FlagState.On)
            """State 9"""
            # eventflag:400721:lot:107211:Watchful Spirit
            SetEventFlag(400721, FlagState.On)
    """State 24"""
    Label('L0')
    return 0

def t402002000_x42():
    """State 0,1"""
    if GetEventFlag(20009295):
        """State 5,13"""
        def WhilePaused():
            RequestAnimation(20040, -1)
        assert t402002000_x43()
    else:
        """State 7,6"""
        if not GetEventFlag(20009255):
            """State 2,8,9"""
            SetEventFlag(20009287, FlagState.On)
            """State 14"""
            assert t402002000_x57()
            """State 10"""
            # talk:102030001:"A-Ah!"
            # talk:102030002:"Who art thou, stranger...?"
            # talk:102030003:"...by the look of thee, another of Messmer's peons, methinks."
            # talk:102030004:"Tell me, dost thy kind never weary grow?"
            # talk:102030005:"How do these old bones fascinate thee yet?"
            # talk:102030006:"Our lands were by thy kind set aflame, our tower by thy kind veiled in shadow."
            # talk:102030007:"Thou cam'st, robbing us of all, spoiling all. Have ye not basked in these deeds long enough?"
            # talk:102030008:"Listen, progeny of the wanton strumpet."
            # talk:102030009:"For thy sins thou shalt have thy recompense—\nthe sacred beast shall unleash its ire."
            # talk:102030010:"Till then, with this old hag do what thou wilt, for all the good it'll do thee in the end!"
            def WhilePaused():
                RequestAnimation(20020, -1)
            assert t402002000_x30(text4=102030001, flag23=20009255, mode5=1)
        elif not GetEventFlag(20009256):
            """State 3,11"""
            # talk:102031000:"For what reason dost thou falter, villain?"
            # talk:102031001:"Enact thy sordid work with fullest pride."
            # talk:102031002:"Else tuck away thy tail and leave for good,"
            # talk:102031003:"loathsome issue of the rotten strumpet!"
            def WhilePaused():
                RequestAnimation(20020, -1)
            assert t402002000_x30(text4=102031000, flag23=20009256, mode5=1)
        else:
            """State 4,12"""
            # talk:102032000:"Be gone!"
            # talk:102032001:"These lands were ours since times of old."
            def WhilePaused():
                RequestAnimation(20020, -1)
            assert t402002000_x30(text4=102032000, flag23=20009257, mode5=1)
    """State 15"""
    return 0

def t402002000_x43():
    """State 0,1"""
    if not GetEventFlag(20009278):
        """State 2,4"""
        SetEventFlag(20002714, FlagState.On)
        """State 9"""
        # talk:102050000:"A curse upon thee, rotten miscreant."
        # talk:102050001:"A curse upon the strumpet's progeny, upon Marika's children each and all."
        # talk:102050002:"The curse of the omen shall strike thee down..."
        # talk:102050003:"In the form of the sacred beast's ire."
        assert t402002000_x30(text4=102050000, flag23=20009278, mode5=1)
    else:
        """State 3,6"""
        SetEventFlag(20002725, FlagState.Off)
        """State 10"""
        # talk:102051000:"May the curse strike thee..."
        # talk:102051001:"To the very last..."
        call = t402002000_x30(text4=102051000, flag23=20009279, mode5=1)
        def WhilePaused():
            GiveSpEffectToSelf(9625)
        if call.Done():
            pass
        elif GetDistanceToPlayer() > 5:
            """State 7,11"""
            assert t402002000_x32()
            """State 8"""
            SetEventFlag(20009279, FlagState.Off)
    """State 5"""
    SetEventFlag(20002725, FlagState.On)
    """State 12"""
    return 0

def t402002000_x44():
    """State 0,4"""
    SetEventFlag(20002726, FlagState.On)
    """State 1"""
    if not GetEventFlag(20009263):
        """State 2,7"""
        # talk:102070000:"I implore, vessel of the sacred beast..."
        # talk:102070001:"Have my son accompany thee to war."
        # talk:102070002:"And dance thy dance of beauteous choler."
        # talk:102070003:"Take vengeance upon Messmer and his lot."
        # talk:102070004:"They who betrayed us, aye, they who burned us..."
        # talk:102070005:"Let them face in thy wrath their just deserts."
        # talk:102070006:"My song will I sing...in service to thee."
        assert t402002000_x30(text4=102070000, flag23=20009263, mode5=1)
        """State 5"""
        # eventflag:400721:lot:107211:Watchful Spirit
        SetEventFlag(400721, FlagState.Off)
        """State 9"""
        # lot:107211:Watchful Spirit
        assert t402002000_x49(lot1=107211)
    else:
        """State 3,6"""
        SetEventFlag(20002738, FlagState.Off)
        """State 10"""
        assert t402002000_x59()
        """State 8"""
        # talk:102071000:"O Sculpted keeper, channel thy choler, into the most resplendent of dances."
        # talk:102071001:"My song will I sing...in service to thee."
        assert t402002000_x30(text4=102071000, flag23=20009264, mode5=1)
    """State 11"""
    return 0

def t402002000_x45():
    """State 0,1"""
    SetEventFlag(20002726, FlagState.On)
    """State 7"""
    assert t402002000_x59()
    """State 2"""
    if not GetEventFlag(20009292):
        """State 3,5"""
        assert t402002000_x46()
    else:
        """State 4,6"""
        assert t402002000_x47()
    """State 8"""
    return 0

def t402002000_x46():
    """State 0,1"""
    if not GetEventFlag(20009265):
        """State 2,4"""
        # talk:102090000:"Welcome,"
        # talk:102090001:"O glorious Sculpted Keeper."
        # talk:102090002:"Thou'rt kind indeed, to this aged crone."
        # talk:102090003:"..."
        # talk:102090004:"Pardon me, my dear, where are my manners!"
        # talk:102090005:"Surely thou must hunger, O Sculpted Keeper?"
        # talk:102090006:"I prithee, partake of this modest dish."
        # talk:102090007:"Tis only plain fare, but sup to the lees, and it will surely grant thee ample vigour."
        assert t402002000_x30(text4=102090000, flag23=20009265, mode5=1)
        """State 6"""
        # lot:107200:Scorpion Stew
        assert t402002000_x49(lot1=107200)
    else:
        """State 3,5"""
        # talk:102091000:"Shouldst thou be by hunger's pangs beset, I implore thee, partake of my stew."
        # talk:102091001:"Thou'rt sure to feel thy vigour restored."
        # talk:102091002:"Though, if the flavour doth thy tongue offend, I care not if thou throwest it away."
        assert t402002000_x30(text4=102091000, flag23=20009266, mode5=1)
    """State 7"""
    return 0

def t402002000_x47():
    """State 0,1"""
    # goods:2001200:Scorpion Stew
    if (not GetEventFlag(20002721) and not GetEventFlag(20002720) and ComparePlayerInventoryNumber(ItemType.Goods,
        2001200, CompareType.Equal, 0, False)):
        """State 2,8"""
        # talk:102097000:"Welcome,"
        # talk:102097001:"O glorious Sculpted Keeper."
        # talk:102097002:"What a joy it is to see thee again."
        # talk:102097003:"..."
        # talk:102097004:"Oh, I know..."
        # talk:102097005:"Dost thou hunger, noble guest?"
        # talk:102097006:"Prithee take with thee more scorpion stew."
        # talk:102097007:"I've an inkling thou might have need of more."
        assert t402002000_x30(text4=102097000, flag23=20009269, mode5=1)
        """State 6"""
        SetEventFlag(20002720, FlagState.On)
        """State 12"""
        # lot:107200:Scorpion Stew
        assert t402002000_x49(lot1=107200)
    elif GetEventFlag(20002720):
        """State 3,9"""
        # talk:102098000:"I implore thee, partake of my stew, shouldst thou be by hunger's pangs beset."
        # talk:102098001:"Thou'rt sure to feel thy vigour restored."
        # talk:102098002:"Though, if the flavour doth thy tongue offend, I care not if thou throwest it away."
        assert t402002000_x30(text4=102098000, flag23=20009270, mode5=1)
    elif not GetEventFlag(20002721):
        """State 4,10"""
        # talk:102095000:"Welcome,"
        # talk:102095001:"O glorious Sculpted Keeper."
        # talk:102095002:"What a joy it is to see thee again."
        # talk:102095003:"..."
        # talk:102095004:"Thou possessest yet my scorpion stew..."
        # talk:102095005:"The broth is mine own little invention. 'Tis palatable for quite the long while."
        # talk:102095006:"Shouldst thou be by hunger's pangs beset, I implore thee to partake of it."
        assert t402002000_x30(text4=102095000, flag23=20009267, mode5=1)
        """State 7"""
        SetEventFlag(20002721, FlagState.On)
    else:
        """State 5,11"""
        # talk:102096000:"I implore thee, partake of my stew, shouldst thou be by hunger's pangs beset."
        # talk:102096001:"Thou'rt sure to feel thy vigour restored."
        # talk:102096002:"Though, if the flavour doth thy tongue offend, I care not if thou throwest it away."
        assert t402002000_x30(text4=102096000, flag23=20009268, mode5=1)
    """State 13"""
    return 0

def t402002000_x48():
    """State 0,1"""
    if GetEventFlag(20009289):
        """State 9,18"""
        # talk:102029000:"..."
        def WhilePaused():
            RequestAnimation(20030, -1)
        assert t402002000_x30(text4=102029000, flag23=20009283, mode5=1)
    elif not GetEventFlag(20009272):
        """State 2,12"""
        # talk:102100000:"Heavens! Great and gallant Sculpted Keeper!"
        # talk:102100001:"I know it in my bones..."
        # talk:102100002:"Thy deed is done!"
        # talk:102100003:"A worthy deed no doubt, to bring our foes what surely was deserved recompense!"
        # talk:102100004:"Ohh! Ohhh!"
        # talk:102100005:"Heaven hath borne witness to our plight,"
        # talk:102100006:"thy gleaming wrath, and unparalleled dance."
        # talk:102100007:"Though a trifle it might seem to thee, I have prepared a dish in celebration."
        # talk:102100008:"T'would please me much if thou might partake."
        # talk:102100009:"Partake, partake, until thou art sated."
        def WhilePaused():
            RequestAnimation(20020, -1)
        assert t402002000_x30(text4=102100000, flag23=20009272, mode5=1)
        """State 17"""
        # lot:107220:Gourmet Scorpion Stew
        assert t402002000_x49(lot1=107220)
    elif not GetEventFlag(20009273):
        """State 3,13"""
        # talk:102110000:"O Sculpted Keeper,"
        # talk:102110001:"I offer my thanks."
        # talk:102110002:"Thou danced with passing wrath and beauty, such that rightfully avenged we would be..."
        # talk:102110003:"I have never known such joy as this."
        def WhilePaused():
            RequestAnimation(20020, -1)
        assert t402002000_x30(text4=102110000, flag23=20009273, mode5=1)
    elif not GetEventFlag(20009274):
        """State 4,14"""
        # talk:102120000:"Sculpted Keeper,"
        # talk:102120001:"O great and gallant Sculpted Keeper..."
        # talk:102120002:"Wert thou by this old maid unduly push'd? Into facing such labours as thou didst?"
        # talk:102120003:"Has our grave resentment fettered thee?"
        # talk:102120004:"With such bounteous fury didst thou dance..."
        # talk:102120005:"I cannot presume thou didst not suffer..."
        # talk:102120006:"Please, I ask thee, allow thyself some rest."
        # talk:102120007:"None of the tower would dare interfere."
        # talk:102120008:"And if one should, I'll see to them myself!"
        # talk:102120009:"Ha ha ha..."
        def WhilePaused():
            RequestAnimation(20020, -1)
        assert t402002000_x30(text4=102120000, flag23=20009274, mode5=1)
        """State 8"""
        SetEventFlag(20009280, FlagState.On)
    elif not GetEventFlag(20009275):
        """State 5,19"""
        assert t402002000_x57()
        """State 15"""
        # talk:102121000:"Apologies, O noble visitor."
        # talk:102121001:"But wouldst thou permit me a little rest?"
        # talk:102121002:"Mine eyes are oft apt to glaze over—the years taking their toll, 'tis plain to see."
        # talk:102121003:"Even telling dream from reality...is a task increasingly beyond me..."
        def WhilePaused():
            RequestAnimation(20020, -1)
        assert t402002000_x30(text4=102121000, flag23=20009275, mode5=1)
        """State 7"""
        SetEventFlag(20009281, FlagState.Off)
    else:
        """State 6,20"""
        assert t402002000_x57()
        """State 16"""
        # talk:102122000:"Apologies, O noble visitor..."
        # talk:102122001:"But wouldst thou permit me a little rest...?"
        def WhilePaused():
            RequestAnimation(20020, -1)
        assert t402002000_x30(text4=102122000, flag23=20009276, mode5=1)
        """State 10"""
        SetEventFlag(20009281, FlagState.Off)
        """State 11"""
        SetEventFlag(20009294, FlagState.On)
    """State 21"""
    return 0

def t402002000_x49(lot1=_):
    """State 0,1"""
    SetEventFlag(20002719, FlagState.On)
    """State 2"""
    assert t402002000_x3(lot1=lot1)
    """State 3"""
    return 0

def t402002000_x50():
    """State 0,1"""
    if not GetEventFlag(20009260):
        """State 5,12"""
        SetEventFlag(20009295, FlagState.On)
        """State 22"""
        SetEventFlag(20002739, FlagState.On)
        """State 8"""
        SetEventFlag(20009260, FlagState.On)
        """State 13"""
        SetEventFlag(20002714, FlagState.On)
        """State 14"""
        if not GetEventFlag(20009287):
            """State 15,16"""
            SetEventFlag(20009287, FlagState.On)
            """State 27"""
            assert t402002000_x56(flag10=20002722)
            """State 24"""
            # talk:102041000:"A-Argh!"
            # talk:102041001:"Again!"
            # talk:102041002:"Messmer's peon come to plague me!"
            # talk:102041003:"Act as thou wilt, but still must I ask... Is killing me truly within thy pow'r?"
            # talk:102041004:"Didst thou imagine I would beg thee cease?"
            # talk:102041005:"Nay, nay, do what thou wilt to this poor soul!"
            # talk:102041006:"Heaven shall judge thee all for thy deeds!"
            # talk:102041007:"Aaaaaargh!"
            assert t402002000_x31(text1=102041000, mode4=1)
        else:
            """State 17,26"""
            # talk:102040000:"Well! 'Tis no surprise. Thou hast thy choice made!"
            # talk:102040001:"Act as thou wilt, but still must I ask... Is killing me truly within thy pow'r?"
            # talk:102040002:"Didst thou imagine I would beg thee cease?"
            # talk:102040003:"Nay, nay, do what thou wilt to this poor soul!"
            # talk:102040004:"Heaven shall judge thee all for thy deeds!"
            # talk:102040005:"Aaaaaargh!"
            assert t402002000_x31(text1=102040000, mode4=1)
        """State 18,2"""
        def WhilePaused():
            RequestAnimation(20020, -1)
        if CheckSpecificPersonTalkHasEnded(0):
            """State 3,19"""
            SetEventFlag(20009285, FlagState.On)
            Goto('L0')
        elif GetEventFlag(20000800):
            """State 20"""
            pass
        elif GetEventFlag(20009299):
            """State 23"""
            pass
        """State 28"""
        assert t402002000_x32()
        """State 21"""
        SetEventFlag(20002740, FlagState.On)
    elif GetEventFlag(20009278) and not GetEventFlag(20002725):
        """State 6,4"""
        SetEventFlag(20009279, FlagState.On)
        """State 25"""
        # talk:102051000:"May the curse strike thee..."
        # talk:102051001:"To the very last..."
        assert t402002000_x31(text1=102051000, mode4=1)
        """State 9"""
        def WhilePaused():
            RequestAnimation(20040, -1)
        assert CheckSpecificPersonTalkHasEnded(0)
        """State 10,11"""
        SetEventFlag(20002725, FlagState.On)
    else:
        """State 7"""
        pass
    """State 29"""
    Label('L0')
    return 0

def t402002000_x51():
    """State 0,4"""
    if not GetEventFlag(20002711):
        """State 5,7"""
        if not GetEventFlag(20002724):
            """State 8,1"""
            SetEventFlag(20002726, FlagState.On)
            """State 16"""
            SetEventFlag(20002729, FlagState.On)
            """State 9"""
            if not GetEventFlag(21010800):
                """State 10,19"""
                # talk:102130000:"Sculpted Keeper!"
                # talk:102130001:"What hath come over thee!"
                # talk:102130002:"Look at me! I am not thine enemy!"
                # talk:102130003:"Messmer and his sordid lot are elsewhere!"
                assert t402002000_x31(text1=102130000, mode4=1)
            else:
                """State 11,21"""
                assert t402002000_x56(flag10=20002722)
                """State 13"""
                SetEventFlag(20009281, FlagState.Off)
                """State 20"""
                # talk:102170000:"Sculpted Keeper!"
                # talk:102170001:"What hath come over thee!"
                # talk:102170002:"I beg of thee, please halt thy hallowed hand!"
                assert t402002000_x31(text1=102170000, mode4=1)
            """State 12,2"""
            if CheckSpecificPersonTalkHasEnded(0):
                """State 14"""
                pass
            elif GetEventFlag(20009299):
                """State 18,22"""
                assert t402002000_x32()
            elif GetEventFlag(20002724):
                """State 3"""
                Goto('L1')
            """State 15"""
            SetEventFlag(20002711, FlagState.On)
            """State 17"""
            SetEventFlag(20002729, FlagState.Off)
        else:
            """State 6"""
            Label('L0')
    else:
        Goto('L0')
    """State 23"""
    Label('L1')
    return 0

def t402002000_x52():
    """State 0"""
    while True:
        """State 1"""
        if not GetEventFlag(20009287) and not GetEventFlag(20000800):
            """State 2,31"""
            # talk:102029000:"..."
            call = t402002000_x58(flag5=21010800, flag6=20002716, flag7=20002717, flag8=20002723, text2=102029000,
                                  flag9=20009261)
            if call.Done():
                break
            elif GetEventFlag(20009287):
                """State 7"""
                pass
            elif GetEventFlag(20000800):
                """State 18"""
                pass
            elif GetEventFlag(20002716) and not GetEventFlag(20002723):
                """State 19,35"""
                assert t402002000_x32()
                """State 39"""
                assert t402002000_x38(flag2=20002716, flag3=20002717)
        elif GetEventFlag(20009260) and not GetEventFlag(20009278) and not GetEventFlag(20000800):
            """State 6,26"""
            call = t402002000_x53()
            if call.Done():
                break
            elif GetEventFlag(20000800):
                """State 15"""
                pass
        elif GetEventFlag(20000800) and not GetEventFlag(20009286) and not GetEventFlag(20002747):
            """State 8,32"""
            # talk:102058000:"..."
            call = t402002000_x58(flag5=21010800, flag6=20002745, flag7=20002746, flag8=20002723, text2=102058000,
                                  flag9=20009262)
            if call.Done():
                break
            elif GetEventFlag(20002716) and not GetEventFlag(20002723):
                """State 20,36"""
                assert t402002000_x32()
                """State 40"""
                assert t402002000_x38(flag2=20002716, flag3=20002717)
        elif GetEventFlag(20009271) and not GetEventFlag(20009290) and not GetEventFlag(20002711) and not GetEventFlag(20002718):
            """State 3,42"""
            # talk:102080000:"O Horn-deck'd beast, from higher sphere deliver'd."
            # talk:102080001:"We beg of thee to dance and cavort."
            # talk:102080002:"Dance and cavort, cleanse all that thou wilt."
            # talk:102080003:"Cruelty, woe, and those who plague the tower."
            # talk:102080004:"Cleanse away the strumpet's vile progeny."
            call = t402002000_x60(flag1=20009290, flag2=20002726, flag3=20002727, flag4=20002723, text1=102080000)
            if call.Done():
                break
            elif GetEventFlag(20002724):
                """State 11,27"""
                def WhilePaused():
                    RequestAnimation(20020, -1)
                assert t402002000_x54()
                break
            elif GetEventFlag(20002726) and not GetEventFlag(20002723):
                """State 21,37"""
                assert t402002000_x32()
                """State 41"""
                assert t402002000_x38(flag2=20002726, flag3=20002727)
            elif GetEventFlag(20002718) and GetDistanceToPlayer() > 12:
                """State 16,33"""
                assert t402002000_x32()
        elif GetEventFlag(20002711):
            """State 9,29"""
            assert t402002000_x55()
            """State 10"""
        elif GetEventFlag(20009281) and not GetEventFlag(20009289):
            """State 13,30"""
            # talk:102029000:"..."
            call = t402002000_x36(flag11=20009289, flag12=20002716, flag13=20002717, mode1=0, flag14=20002723,
                                  text3=102029000)
            if call.Done():
                break
            elif GetEventFlag(20002718) and GetDistanceToPlayer() > 12:
                """State 17,34"""
                assert t402002000_x32()
            elif GetEventFlag(20002716) and not GetEventFlag(20002723):
                """State 22,38"""
                assert t402002000_x32()
        else:
            """State 4,25"""
            # actionbutton:6000:"Talk"
            call = t402002000_x0(actionbutton1=6000, flag19=6001, flag24=6000, flag25=6000, flag26=6000, flag27=6000,
                                 flag18=6000)
            if call.Done():
                break
            elif GetEventFlag(20002724):
                """State 12,28"""
                def WhilePaused():
                    RequestAnimation(20020, -1)
                assert t402002000_x54()
                break
            elif GetEventFlag(20002718) and GetDistanceToPlayer() > 12:
                """State 24,43"""
                assert t402002000_x32()
            elif GetEventFlag(20009271) and not GetEventFlag(21010800) and not GetEventFlag(20002718):
                """State 5"""
                pass
            elif GetEventFlag(20009281) and not GetEventFlag(20009289):
                """State 14"""
                pass
            elif GetEventFlag(20000800) and not GetEventFlag(20009286) and not GetEventFlag(20002747):
                """State 23"""
                pass
    """State 44"""
    return 0

def t402002000_x53():
    """State 0"""
    while True:
        """State 9"""
        # actionbutton:6000:"Talk"
        call = t402002000_x0(actionbutton1=6000, flag19=6001, flag24=6000, flag25=6000, flag26=6000, flag27=6000,
                             flag18=6000)
        if call.Done():
            break
        elif GetEventFlag(20002723) and not GetEventFlag(20009278) and not GetEventFlag(20002714) and not GetEventFlag(20002715):
            pass
        elif (not GetEventFlag(20009278) and GetEventFlag(20002714) and CheckSpecificPersonTalkHasEnded(0) and
              not GetEventFlag(20002715)):
            Goto('L0')
        """State 1,2"""
        SetEventFlag(20002714, FlagState.On)
        """State 10"""
        # talk:102050000:"A curse upon thee, rotten miscreant."
        # talk:102050001:"A curse upon the strumpet's progeny, upon Marika's children each and all."
        # talk:102050002:"The curse of the omen shall strike thee down..."
        # talk:102050003:"In the form of the sacred beast's ire."
        assert t402002000_x31(text1=102050000, mode4=1)
        """State 4"""
        RequestAnimation(20040, -1)
        def WhilePaused():
            GiveSpEffectToSelf(9626)
        if CheckSpecificPersonTalkHasEnded(0):
            """State 5,3"""
            SetEventFlag(20009278, FlagState.On)
            """State 8"""
            SetEventFlag(20002725, FlagState.On)
            continue
        elif not GetEventFlag(20002723):
            """State 6,11"""
            assert t402002000_x32()
            continue
        """State 7"""
        Label('L0')
        """State 12"""
        assert t402002000_x38(flag2=20002714, flag3=20002715)
    """State 13"""
    return 0

def t402002000_x54():
    """State 0,4"""
    if not GetEventFlag(21010800):
        """State 5,8"""
        # talk:102150000:"I see thy purpose now! Clear as day!"
        # talk:102150001:"A sacrifice thou wouldst make of me."
        # talk:102150002:"The sacred beast appeareth fully wroth, such tumult it wreaketh from within thee..."
        # talk:102150003:"Ohh! Ohhh!"
        # talk:102150004:"Feast upon these aged bones, sacred beast!"
        # talk:102150005:"Wolf down ev'ry crumb, and wax fully wroth!"
        # talk:102150006:"If this direful act serves the judgement thou shalt upon Marika's offspring loose—"
        # talk:102150007:"Then for thy cause will I gladly succumb!"
        # talk:102150008:"Aaaaaargh..."
        assert t402002000_x31(text1=102150000, mode4=1)
    else:
        """State 6,9"""
        # talk:102190000:"O sacred beast..."
        # talk:102190001:"I see thy purpose now! Wax wroth to thy heart's content, wild and free."
        # talk:102190002:"And then..."
        # talk:102190003:"In exchange for this woman's life..."
        # talk:102190004:"Release the Sculpted Keeper from thy rage."
        # talk:102190005:"I ask thee at my last, O sacred beast..."
        assert t402002000_x31(text1=102190000, mode4=1)
    """State 7,1"""
    def WhilePaused():
        GiveSpEffectToSelf(9626)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 2,3"""
    SetEventFlag(20009282, FlagState.On)
    """State 10"""
    return 0

def t402002000_x55():
    """State 0,1"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if GetEventFlag(20002724):
        """State 6,12"""
        SetEventFlag(20002711, FlagState.Off)
    elif GetEventFlag(20009299):
        """State 18,15"""
        Label('L0')
        SetEventFlag(20002741, FlagState.On)
        """State 16"""
        SetEventFlag(20009299, FlagState.Off)
        """State 17"""
        SetEventFlag(20009284, FlagState.Off)
        """State 3"""
        if GetDistanceToPlayer() < 10:
            """State 11,13"""
            SetEventFlag(20002718, FlagState.On)
            """State 10"""
            if not GetEventFlag(21010800):
                """State 4,19"""
                # talk:102140000:"Sculpted Keeper, art thou now becalmed?"
                # talk:102140001:"Worry not, thy deeds were not thine own."
                # talk:102140002:"Twas the thrashing rage of the sacred beast, spilling out from within thee, I am sure..."
                # talk:102140003:"Tis bound to occur, once in a while..."
                # talk:102140004:"See! I am just fine. No harm done at all."
                assert t402002000_x31(text1=102140000, mode4=1)
            else:
                """State 9,20"""
                # talk:102180000:"Sculpted Keeper, art thou now becalmed?"
                # talk:102180001:"Worry not, thy deeds were not thine own."
                # talk:102180002:"Twas the thrashing rage of the sacred beast, spilling out from within thee, I am sure..."
                # talk:102180003:"Tis bound to occur, once in a while..."
                # talk:102180004:"See! I am just fine. No harm done at all."
                assert t402002000_x31(text1=102180000, mode4=1)
        else:
            """State 5"""
            pass
        """State 7"""
        SetEventFlag(20002712, FlagState.Off)
        """State 8"""
        SetEventFlag(20002711, FlagState.Off)
    elif GetEventFlag(20002712):
        """State 14"""
        Goto('L0')
    """State 21"""
    return 0

def t402002000_x56(flag10=_):
    """State 0,1"""
    SetEventFlag(flag10, FlagState.On)
    """State 3"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 2"""
    SetEventFlag(flag10, FlagState.Off)
    """State 4"""
    return 0

def t402002000_x57():
    """State 0,1"""
    if DoesSelfHaveSpEffect(9776):
        """State 2,4"""
        assert t402002000_x56(flag10=20002733)
    else:
        """State 3"""
        pass
    """State 5"""
    return 0

def t402002000_x58(flag5=21010800, flag6=_, flag7=_, flag8=20002723, text2=_, flag9=_):
    """State 0"""
    while True:
        """State 5"""
        # actionbutton:6000:"Talk"
        call = t402002000_x0(actionbutton1=6000, flag19=6001, flag24=6000, flag25=6000, flag26=6000, flag27=6000,
                             flag18=6000)
        if call.Done():
            break
        elif not GetEventFlag(flag5) and not GetEventFlag(flag6) and not GetEventFlag(flag7) and GetEventFlag(flag8):
            """State 1,3,4"""
            SetEventFlag(flag9, FlagState.On)
            """State 7"""
            assert t402002000_x37(flag2=flag6, text1=text2)
        elif not GetEventFlag(flag5) and GetEventFlag(flag6) and not GetEventFlag(flag7) and CheckSpecificPersonTalkHasEnded(0):
            """State 2,6"""
            assert t402002000_x38(flag2=flag6, flag3=flag7)
    """State 8"""
    return 0

def t402002000_x59():
    """State 0,1"""
    if not GetEventFlag(20002743):
        """State 2,4"""
        if DoesSelfHaveSpEffect(9777):
            """State 5,8"""
            assert t402002000_x56(flag10=20002735)
        else:
            """State 6,7"""
            Label('L0')
    else:
        """State 3"""
        Goto('L0')
    """State 9"""
    return 0

def t402002000_x60(flag1=20009290, flag2=20002726, flag3=20002727, flag4=20002723, text1=102080000):
    """State 0"""
    while True:
        """State 5"""
        # actionbutton:6000:"Talk"
        call = t402002000_x0(actionbutton1=6000, flag19=6001, flag24=6000, flag25=6000, flag26=6000, flag27=6000,
                             flag18=6000)
        if call.Done():
            break
        elif not GetEventFlag(flag1) and not GetEventFlag(flag2) and not GetEventFlag(flag3) and GetEventFlag(flag4):
            """State 2,1,6"""
            assert t402002000_x37(flag2=flag2, text1=text1)
            """State 3"""
            SetEventFlag(20002738, FlagState.On)
        elif not GetEventFlag(flag1) and GetEventFlag(flag2) and not GetEventFlag(flag3) and CheckSpecificPersonTalkHasEnded(0):
            """State 4,7"""
            assert t402002000_x38(flag2=flag2, flag3=flag3)
    """State 8"""
    return 0

