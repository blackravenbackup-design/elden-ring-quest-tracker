# -*- coding: utf-8 -*-
def t301006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t301006000_x6(flag4=3183, flag5=3181, flag6=3182, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag7=6000, flag8=6001, flag9=6000, flag10=6000, flag11=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t301006000_1000():
    """State 0,2,3"""
    assert t301006000_x38()
    """State 1"""
    EndMachine(1000)
    Quit()

def t301006000_1001():
    """State 0,2,3"""
    assert t301006000_x39()
    """State 1"""
    EndMachine(1001)
    Quit()

def t301006000_1101():
    """State 0,2,3"""
    assert t301006000_x40()
    """State 1"""
    EndMachine(1101)
    Quit()

def t301006000_1102():
    """State 0,2,3"""
    t301006000_x41()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t301006000_1103():
    """State 0,2,3"""
    assert t301006000_x42()
    """State 1"""
    EndMachine(1103)
    Quit()

def t301006000_2000():
    """State 0,2,3"""
    assert t301006000_x43()
    """State 1"""
    EndMachine(2000)
    Quit()

def t301006000_x0(actionbutton1=_, flag8=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000, flag7=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag8) or GetEventFlag(flag13) or GetEventFlag(flag14) or GetEventFlag(flag15) or
                GetEventFlag(flag16))
        """State 4"""
        assert not GetEventFlag(flag7)
        """State 2"""
        if (GetEventFlag(flag7) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag8) and not GetEventFlag(flag13) and not GetEventFlag(flag14)
            and not GetEventFlag(flag15) and not GetEventFlag(flag16))):
            pass
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t301006000_x1():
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

def t301006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t301006000_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t301006000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t301006000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t301006000_x1()
    else:
        """State 4,7"""
        call = t301006000_x35()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t301006000_x1()
    """State 9"""
    return 0

def t301006000_x5():
    """State 0,1"""
    assert t301006000_x1()
    """State 2"""
    return 0

def t301006000_x6(flag4=3183, flag5=3181, flag6=3182, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag7=6000, flag8=6001, flag9=6000, flag10=6000, flag11=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t301006000_x23(flag4=flag4, flag5=flag5, flag6=flag6, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10,
                              flag11=flag11, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t301006000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t301006000_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag7=6000, flag8=6001, flag9=6000,
                  flag10=6000, flag11=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t301006000_x10(actionbutton1=actionbutton1, flag7=flag7, flag8=flag8, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t301006000_x14(val1=val1, z1=z1)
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
        elif GetEventFlag(flag11):
            Goto('L0')
        elif GetEventFlag(flag9) and not GetEventFlag(flag10) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t301006000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t301006000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t301006000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t301006000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t301006000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t301006000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t301006000_x9(flag4=3183, val2=10, val3=12):
    """State 0,8"""
    assert t301006000_x37()
    """State 1"""
    if GetEventFlag(flag4):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t301006000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t301006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t301006000_x10(actionbutton1=6000, flag7=6000, flag8=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t301006000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t301006000_x0(actionbutton1=actionbutton1, flag8=flag8, flag13=6000, flag14=6000, flag15=6000,
                flag16=6000, flag7=flag7))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t301006000_x11(machine1=_, val6=_):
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

def t301006000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t301006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t301006000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t301006000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t301006000_x13():
    """State 0,1"""
    assert t301006000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t301006000_x14(val1=5, z1=1):
    """State 0,2"""
    assert t301006000_x24()
    """State 1"""
    call = t301006000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t301006000_x26()
    """State 4"""
    return 0

def t301006000_x15():
    """State 0,1"""
    assert t301006000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t301006000_x16(val5=12):
    """State 0,1"""
    call = t301006000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t301006000_x27()
    """State 3"""
    return 0

def t301006000_x17():
    """State 0,1"""
    assert t301006000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t301006000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t301006000_x37()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t301006000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t301006000_x29()
    """Unused"""
    """State 6"""
    return 0

def t301006000_x19():
    """State 0,2"""
    call = t301006000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t301006000_x20():
    """State 0,1"""
    assert t301006000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t301006000_x21():
    """State 0,1"""
    assert t301006000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t301006000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t301006000_x23(flag4=3183, flag5=3181, flag6=3182, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag7=6000, flag8=6001, flag9=6000, flag10=6000, flag11=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t301006000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag7=flag7, flag8=flag8, flag9=flag9, flag10=flag10, flag11=flag11, z1=z1, z2=z2,
                             z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag4):
            """State 3"""
            Label('L0')
            call = t301006000_x9(flag4=flag4, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag4):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag5) or GetEventFlag(flag6):
            """State 2"""
            call = t301006000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag4):
                Goto('L0')
            elif not GetEventFlag(flag5) and not GetEventFlag(flag6):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t301006000_x36() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t301006000_x24():
    """State 0,1"""
    assert t301006000_x25()
    """State 2"""
    return 0

def t301006000_x25():
    """State 0,1"""
    assert t301006000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t301006000_x26():
    """State 0,1"""
    call = t301006000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t301006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t301006000_x27():
    """State 0,1"""
    call = t301006000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t301006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t301006000_x28():
    """State 0,1"""
    call = t301006000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t301006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t301006000_x29():
    """State 0,1"""
    call = t301006000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t301006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t301006000_x30(text4=_, flag12=_, mode6=1):
    """State 0,5"""
    assert t301006000_x2() and CheckSpecificPersonTalkHasEnded(0)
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
    SetEventFlag(flag12, FlagState.On)
    """State 6"""
    return 0

def t301006000_x31(text3=_, mode5=1):
    """State 0,4"""
    assert t301006000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t301006000_x32(text1=_, flag1=_, mode4=1):
    """State 0,5"""
    assert t301006000_x34() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t301006000_x33(text2=_, mode3=1):
    """State 0,4"""
    assert t301006000_x34() and CheckSpecificPersonTalkHasEnded(0)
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

def t301006000_x34():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t301006000_x35():
    """State 0,1"""
    assert t301006000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t301006000_x36():
    """State 0,1"""
    assert t301006000_x1()
    """State 2"""
    return 0

def t301006000_x37():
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

def t301006000_x38():
    """State 0,1"""
    if GetEventFlag(3185):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x44()
    elif GetEventFlag(3187):
        """State 4"""
        assert t301006000_x45()
    elif GetEventFlag(3191):
        """State 8"""
        assert t301006000_x58()
    elif GetEventFlag(3188):
        """State 5"""
        assert t301006000_x46()
    elif GetEventFlag(3189):
        """State 6"""
        assert t301006000_x47()
    elif GetEventFlag(3190):
        """State 7"""
        assert t301006000_x48()
    else:
        """State 2"""
        pass
    """State 9"""
    return 0

def t301006000_x39():
    """State 0,1"""
    if not GetEventFlag(1035449235):
        """State 2,4"""
        # talk:30180400:"You will die nameless, without ceremony."
        assert t301006000_x33(text2=30180400, mode3=1)
    else:
        """State 3,5"""
        # talk:30180500:"How does it feel to die a failure?"
        assert t301006000_x33(text2=30180500, mode3=1)
    """State 6"""
    return 0

def t301006000_x40():
    """State 0,1,2"""
    assert t301006000_x56(flag2=1042362700, flag3=1042362701)
    """State 3"""
    return 0

def t301006000_x41():
    """State 0,2"""
    if not GetEventFlag(1035449235):
        """State 4"""
        # talk:30180200:"Very well."
        # talk:30180201:"If you mistake kindness for frailty of heart,"
        # talk:30180202:"then perhaps a more physical lesson is in order!"
        assert t301006000_x57(text1=30180200, flag1=1042369205)
    elif True:
        """State 5"""
        # talk:30180300:"You disappoint me."
        # talk:30180301:"Perhaps noble blood is too rich for the maidenless."
        # talk:30180302:"Well, no sense in sparing your life now."
        assert t301006000_x57(text1=30180300, flag1=1042369205)
    else:
        """State 3"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 6"""
    return 0

def t301006000_x42():
    """State 0,1"""
    if not GetEventFlag(1035449235):
        """State 2,4"""
        # talk:30180600:"You maidenless runt..."
        # talk:30180601:"Who do you think I am?"
        # talk:30180602:"<groan>"
        assert t301006000_x33(text2=30180600, mode3=1)
    else:
        """State 3,5"""
        # talk:30180700:"Luminary Mohg..."
        # talk:30180701:"Bless the Mohgwyn Dynasty, with love!"
        # talk:30180702:"<groan>"
        assert t301006000_x33(text2=30180700, mode3=1)
    """State 6"""
    return 0

def t301006000_x43():
    """State 0,1"""
    if GetEventFlag(3190) and GetEventFlag(1035449225) and not GetEventFlag(1035449227):
        """State 2,4"""
        # actionbutton:6470:"Offer finger"
        assert (t301006000_x0(actionbutton1=6470, flag8=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000,
                flag7=6000))
    else:
        """State 3,5"""
        # actionbutton:6000:"Talk"
        assert (t301006000_x0(actionbutton1=6000, flag8=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000,
                flag7=6000))
    """State 6"""
    return 0

def t301006000_x44():
    """State 0,1"""
    if GetEventFlag(1042369206):
        """State 2"""
        if GetEventFlag(1042369207):
            """State 3"""
            if not GetEventFlag(1042369208):
                """State 6"""
                # talk:30101300:"Grace's guidance will reveal the path forward, most certainly."
                # talk:30101301:"To Castle Stormveil, over on the cliff."
                # talk:30101302:"The home of the decrepit demigod, Godrick the Grafted."
                assert t301006000_x30(text4=30101300, flag12=1042369208, mode6=1)
            else:
                """State 7"""
                # talk:30101400:"It's time you set off, I should think."
                # talk:30101401:"To Castle Stormveil, on the cliff, where grace would guide you."
                # talk:30101402:"If you seek the Elden Ring, maidenless as you are."
                assert t301006000_x31(text3=30101400, mode5=1)
        else:
            """State 5"""
            # talk:30101200:"Luckily for you, however, there is one shining ray of hope for even the maidenless."
            # talk:30101201:"Me. Varré. Take care to listen."
            # talk:30101202:"Are you familiar with grace? The golden light that gives life to you Tarnished."
            # talk:30101203:"You may also behold its golden rays pointing in a particular direction at times."
            # talk:30101204:"That is the guidance of grace. The path that a Tarnished must travel."
            # talk:30101205:"Mm, indeed. Grace's guidance holds the answers."
            # talk:30101206:"It will lead you Tarnished to the path you are meant to follow."
            # talk:30101207:"Even if it leads you to your grave."
            assert t301006000_x30(text4=30101200, flag12=1042369207, mode6=1)
    else:
        """State 4"""
        # talk:30101100:"Oh, yes... Tarnished, are we?"
        # talk:30101101:"Come to the Lands Between for the Elden Ring, hmm?"
        # talk:30101102:"Of course you have. No shame in it."
        # talk:30101103:"Unfortunately for you, however, you are maidenless."
        # talk:30101104:"Without guidance, without the strength of runes, and without an invitation to the Roundtable Hold..."
        # talk:30101105:"You are fated, it seems, to die in obscurity."
        assert t301006000_x30(text4=30101100, flag12=1042369206, mode6=1)
    """State 8"""
    return 0

def t301006000_x45():
    """State 0,1"""
    if not GetEventFlag(1042369226):
        """State 3,4"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x49()
    else:
        """State 2,5"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x51()
    """State 6"""
    return 0

def t301006000_x46():
    """State 0,1"""
    if not GetEventFlag(1035449206):
        """State 2"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x52()
    else:
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x53()
    """State 4"""
    return 0

def t301006000_x47():
    """State 0,1"""
    if not GetEventFlag(1035449216):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x54()
    else:
        """State 2,3"""
        # talk:30105800:"The cloth is your final trial. Soak it with the blood of a maiden."
        # talk:30105801:"The blood of anyone's maiden will do. You are maidenless, after all."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x31(text3=30105800, mode5=1)
    """State 5"""
    return 0

def t301006000_x48():
    """State 0,1"""
    if not GetEventFlag(1035449225):
        """State 2,9"""
        # talk:30105400:"Ahh, my lambkin."
        # talk:30105401:"You've completed your final trial."
        # talk:30105402:"And with this, you are a formal inductee."
        # talk:30105403:"A knight who will assist Luminary Mohg, the Lord of Blood, in the establishment of a new dynasty."
        # talk:30105404:"Now, give me your finger."
        # talk:30105405:"This noble blood will be an immutable badge of honor, once it settles. Inside of you."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x31(text3=30105400, mode5=1)
        """State 6"""
        SetEventFlag(1035449225, FlagState.On)
    elif not GetEventFlag(1035449227):
        """State 3,10"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x60()
    elif not GetEventFlag(1035449226):
        """State 5,7"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x55()
    else:
        """State 4,8"""
        # talk:30105700:"Ahh, it is trying, but we must be patient."
        # talk:30105701:"One day, you will be elevated, deservedly, basking in love."
        # talk:30105702:"Right, my lambkin?"
        # talk:30105703:"Ha ha ha..."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x31(text3=30105700, mode5=1)
    """State 11"""
    return 0

def t301006000_x49():
    """State 0,1"""
    if not GetEventFlag(1042369225):
        """State 2,4"""
        # talk:30102000:"Ohh, well done, well done indeed."
        # talk:30102001:"You made it through that entire mess, all the way to Stormveil."
        # talk:30102002:"And off you trotted to the Roundtable Hold… My sincerest congratulations."
        # talk:30102003:"But, how did you find the Roundtable?"
        # talk:30102004:"Oh, you don't have to say it."
        # talk:30102005:"Before, the Roundtable was chock full of venerated warriors, but now, it's home to puff-chests and has-beens."
        # talk:30102006:"I fear you've been terribly disappointed."
        # talk:30102007:"I don't blame you. But still, the Roundtable has its perks."
        # talk:30102008:"Why not earn a seat? Fly straight and true, so to speak."
        assert t301006000_x31(text3=30102000, mode5=1)
    else:
        """State 3,5"""
        # talk:30102400:"Oh, have you decided to have a go after all? At joining the Roundtable proper?"
        assert t301006000_x31(text3=30102400, mode5=1)
    """State 6"""
    assert t301006000_x50()
    """State 7"""
    return 0

def t301006000_x50():
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:23011000:"I'll fly straight and true!"
    AddTalkListData(1, 23011000, -1)
    # action:23011001:"I don't need a seat"
    AddTalkListData(2, 23011001, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,10"""
        # talk:30102100:"Ahh, then you're interested? A wise choice indeed."
        # talk:30102101:"To join the Roundtable proper, you must acquire a Great Rune, and request audience..."
        # talk:30102102:"...with the Two Fingers, in the inner chamber."
        # talk:30102103:"They are the purported masters of the grace that guides your kind, the Tarnished."
        # talk:30102104:"Mm, yes, pay them a visit, so that you may see for yourself."
        assert t301006000_x31(text3=30102100, mode5=1)
        """State 7"""
        SetEventFlag(1042369226, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 6,11"""
        # talk:30102300:"..."
        # talk:30102301:"Yes, I see. Perhaps it's just as well."
        # talk:30102302:"Besides, you are maidenless. One can only do so much with the materials provided."
        # talk:30102303:"But then again, if you should realise the error of your ways,"
        # talk:30102304:"I'm always willing to hear you out."
        assert t301006000_x31(text3=30102300, mode5=1)
        """State 9"""
        SetEventFlag(1042369225, FlagState.On)
    else:
        """State 8"""
        pass
    """State 12"""
    return 0

def t301006000_x51():
    """State 0,1"""
    if not GetEventFlag(1042369227):
        """State 2,5"""
        # talk:30102200:"Challenge Godrick the Grafted, lord of Stormveil, to acquire a Great Rune."
        # talk:30102201:"Decrepit, he may be, but a demigod he remains. And of course, an inheritor of a Great Rune."
        # talk:30102202:"Worse yet, I hear old Godrick's acquired a ferocious new toy to graft..."
        # talk:30102203:"So. Prepare for the worst."
        assert t301006000_x31(text3=30102200, mode5=1)
        """State 4"""
        SetEventFlag(1042369227, FlagState.On)
    else:
        """State 3,6"""
        # talk:30102500:"What's the matter?"
        # talk:30102501:"Aren't you supposed to be earning your place at the Roundtable Hold?"
        # talk:30102502:"Then you must face Godrick the Grafted, lord of Stormveil,"
        # talk:30102503:"for without a Great Rune, you will not be granted audience."
        # talk:30102504:"With the Two Fingers, in the inner chamber."
        assert t301006000_x31(text3=30102500, mode5=1)
    """State 7"""
    return 0

def t301006000_x52():
    """State 0,1"""
    if not GetEventFlag(1035449205) and not GetEventFlag(1042369235):
        """State 2,16"""
        # talk:30103000:"Ah, there you are."
        # talk:30103001:"You claimed a Great Rune, and had your audience. With the Two Fingers, at the Roundtable Hold."
        # talk:30103002:"What was your impression?"
        assert t301006000_x31(text3=30103000, mode5=1)
        """State 4"""
        Label('L0')
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 5"""
        # action:23011002:"They didn't seem right"
        AddTalkListData(1, 23011002, -1)
        # action:23011003:"They were magnificent"
        AddTalkListData(2, 23011003, -1)
    elif not GetEventFlag(1035449205) and GetEventFlag(1042369235):
        """State 15,20"""
        # talk:30103010:"Ah, there you are."
        # talk:30103011:"You've had your audience. With the Two Fingers, at the Roundtable Hold."
        # talk:30103012:"What was your impression?"
        assert t301006000_x31(text3=30103010, mode5=1)
        Goto('L0')
    else:
        """State 3,17"""
        # talk:30103500:"Oh? Is something wrong?"
        assert t301006000_x31(text3=30103500, mode5=1)
        """State 13"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 14"""
        # action:23011006:"Two Fingers seemed off"
        AddTalkListData(1, 23011006, -1)
        # action:23011007:"They were magnificent"
        AddTalkListData(2, 23011007, -1)
    """State 6"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 7"""
    if GetTalkListEntryResult() == 1:
        """State 8,18"""
        # talk:30103100:"Ah-ha, your intuition serves you well."
        # talk:30103101:"My doubts had been piling up, you see."
        # talk:30103102:"...The words of the Two Fingers cannot be trusted."
        # talk:30103103:"Truly, naught but rambling, senile delusions."
        # talk:30103104:"I believe, that when the Elden Ring was shattered, the Two Fingers were corrupted, their guidance; skewed."
        # talk:30103105:"Even worse, the Fingers harbor no love for our kind."
        # talk:30103106:"That's the part that irks the most."
        assert t301006000_x31(text3=30103100, mode5=1)
        """State 10"""
        SetEventFlag(1035449206, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 9,19"""
        # talk:30103400:"You don't say. Well, what a relief that must be."
        # talk:30103401:"You may go, then. My work here is done."
        # talk:30103402:"May the wisdom of the Two Fingers guide you."
        assert t301006000_x31(text3=30103400, mode5=1)
        """State 12"""
        SetEventFlag(1035449205, FlagState.On)
    else:
        """State 11"""
        pass
    """State 21"""
    return 0

def t301006000_x53():
    """State 0,1"""
    if not GetEventFlag(1035449207):
        """State 2,7"""
        # talk:30103200:"Oh, I have a gift for you, something fit only for the wise."
        assert t301006000_x31(text3=30103200, mode5=1)
        """State 4"""
        SetEventFlag(1035449207, FlagState.On)
        """State 9"""
        # lot:100300:Festering Bloody Finger
        assert t301006000_x3(lot1=100300)
        """State 10"""
        # talk:30103300:"A means for circumventing the draw of the Two Fingers."
        # talk:30103301:"Give it a try, won't you?"
        # talk:30103302:"And if it please you, may we meet again."
        # talk:30103303:"I've high hopes for you. My lambkin."
        assert t301006000_x31(text3=30103300, mode5=1)
    elif not GetEventFlag(1035449208):
        """State 3,8"""
        # talk:30103600:"Be sure to try that finger I gave you."
        # talk:30103601:"There's no reason to dither."
        # talk:30103602:"The Tarnished were spurned by grace, forsaken by the Two Fingers. And now they ask you to mend their crumbling world?"
        # talk:30103603:"Hah, your loyalties are misplaced with them."
        assert t301006000_x31(text3=30103600, mode5=1)
        """State 6"""
        SetEventFlag(1035449208, FlagState.On)
    else:
        """State 5,11"""
        # talk:30103700:"Be sure to try that finger I gave you."
        # talk:30103701:"I'm quite certain that you'll take to it."
        assert t301006000_x31(text3=30103700, mode5=1)
    """State 12"""
    return 0

def t301006000_x54():
    """State 0,9"""
    if not GetEventFlag(1035449215):
        """State 10,17"""
        # talk:30105000:"Oh, lambkin, so pleased you're here."
        # talk:30105001:"I'm glad that you're enjoying my gift."
        # talk:30105002:"Mmm, I knew it from the very start."
        # talk:30105003:"You have a taste for noble blood."
        # talk:30105004:"..."
        # talk:30105005:"I wish to anoint you a proper inductee."
        # talk:30105006:"A knight to serve Luminary Mohg, the Lord of Blood, and establish a new dynasty."
        # talk:30105007:"Luminary Mohg has strength, vision, and of course, love."
        # talk:30105008:"So, what do you say, my lambkin?"
        assert t301006000_x31(text3=30105000, mode5=1)
    else:
        """State 11,18"""
        # talk:30105300:"Oh, it's you."
        # talk:30105301:"Could you tell me once more? Your honest reply."
        assert t301006000_x31(text3=30105300, mode5=1)
    """State 1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:23011004:"Anoint me"
    AddTalkListData(1, 23011004, -1)
    # action:23011005:"I refuse"
    AddTalkListData(2, 23011005, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,13"""
        # talk:30105100:"Mm, yes, who would have it any other way?"
        # talk:30105101:"Now, take this."
        assert t301006000_x31(text3=30105100, mode5=1)
        """State 7"""
        SetEventFlag(1035449216, FlagState.On)
        """State 15"""
        # lot:100310:Lord of Blood's Favor
        assert t301006000_x3(lot1=100310)
        """State 16"""
        # talk:30105105:"For your final trial. Soak the cloth with a maiden's blood."
        # talk:30105106:"Normally, this ritual would involve killing one's own maiden, and recanting the wisdom of the Two Fingers."
        # talk:30105107:"But since you are maidenless, the blood of anyone's maiden will do."
        assert t301006000_x31(text3=30105105, mode5=1)
    elif GetTalkListEntryResult() == 2:
        """State 6,14"""
        # talk:30105200:"Oh my, perhaps you misheard me."
        # talk:30105201:"Nothing wrong with giving you a day or two."
        # talk:30105202:"For your ears to clear out."
        assert t301006000_x31(text3=30105200, mode5=1)
        """State 12"""
        SetEventFlag(1035449215, FlagState.On)
    else:
        """State 8"""
        pass
    """State 19"""
    return 0

def t301006000_x55():
    """State 0,2"""
    # talk:30105500:"Oh, another thing. You should have this."
    assert t301006000_x31(text3=30105500, mode5=1)
    """State 1"""
    SetEventFlag(1035449226, FlagState.On)
    """State 3"""
    # lot:100320:Pureblood Knight's Medal
    assert t301006000_x3(lot1=100320)
    """State 4"""
    # talk:30105600:"A medal granted by the new Mohgwyn dynasty."
    # talk:30105601:"With the power to grant audience with Luminary Mohg."
    # talk:30105602:"I've gone out of my way to provide one to you."
    # talk:30105603:"But you mustn't use it just yet."
    # talk:30105604:"The meeting must wait until the Mohgwyn dynasty commences."
    # talk:30105605:"Luminary Mohg yet slumbers beside the Divinity."
    # talk:30105606:"We must endure a little longer."
    assert t301006000_x31(text3=30105600, mode5=1)
    """State 5"""
    return 0

def t301006000_x56(flag2=1042362700, flag3=1042362701):
    """State 0,1"""
    if not GetEventFlag(flag2):
        """State 3"""
        # talk:30180000:"Oh?"
        assert t301006000_x32(text1=30180000, flag1=flag2, mode4=1)
    elif not GetEventFlag(flag3):
        """State 4"""
        # talk:30180100:"Do you even comprehend?"
        # talk:30180101:"The gravity of this choice."
        assert t301006000_x32(text1=30180100, flag1=flag3, mode4=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t301006000_x57(text1=_, flag1=1042369205):
    """State 0,1"""
    if not GetEventFlag(flag1):
        """State 4"""
        assert t301006000_x32(text1=text1, flag1=flag1, mode4=1)
    else:
        """State 2"""
        pass
    """State 3"""
    Quit()
    """Unused"""
    """State 5"""
    return 0

def t301006000_x58():
    """State 0,5"""
    if not GetEventFlag(1042369235) and GetEventFlag(9101):
        """State 1,6"""
        # talk:30102600:"Ohh, well done, well done indeed."
        # talk:30102601:"You bested Godrick the Grafted, and claimed a Great Rune."
        # talk:30102602:"My congratulations."
        # talk:30102603:"Now, visit the Roundtable Hold."
        # talk:30102604:"For an audience with the Two Fingers, in the inner chamber."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x31(text3=30102600, mode5=1)
        """State 4"""
        Label('L0')
        SetEventFlag(1042369235, FlagState.On)
    elif not GetEventFlag(1042369235):
        """State 2,7"""
        # talk:30102610:"Ohh, well done, well done indeed."
        # talk:30102611:"You felled a demigod, and claimed a Great Rune."
        # talk:30102612:"My congratulations."
        # talk:30102613:"Now, visit the Roundtable Hold."
        # talk:30102614:"For an audience with the Two Fingers, in the inner chamber."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x31(text3=30102610, mode5=1)
        Goto('L0')
    else:
        """State 3,8"""
        # talk:30102700:"Go to the Roundtable Hold."
        # talk:30102701:"For an audience with the Two Fingers, in the inner chamber."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t301006000_x31(text3=30102700, mode5=1)
    """State 9"""
    return 0

def t301006000_x59():
    """State 0,3"""
    assert GetEventFlag(1035442706) and GetEventFlag(1035442709)
    """State 4"""
    assert GetCurrentStateElapsedTime() > 11.5
    """State 9"""
    # talk:30105410:"Oh, good heavens. Clench your teeth, or something."
    assert t301006000_x33(text2=30105410, mode3=1) and GetCurrentStateElapsedTime() > 9
    """State 1"""
    SetEventFlag(1035449227, FlagState.On)
    """State 2"""
    SetEventFlag(9432, FlagState.On)
    """State 5"""
    # eventflag:60270:lot:100340:Bloody Finger
    if not GetEventFlag(60270):
        """State 6,8"""
        # lot:100340:Bloody Finger
        assert t301006000_x3(lot1=100340)
    else:
        """State 7"""
        assert GetCurrentStateElapsedTime() > 4
    """State 10"""
    return 0

def t301006000_x60():
    """State 0,5"""
    SetEventFlag(1035442705, FlagState.On)
    SetEventFlag(1035442708, FlagState.On)
    def ExitPause():
        SetEventFlag(1035442705, FlagState.Off)
        SetEventFlag(1035442708, FlagState.Off)
    assert t301006000_x59() or (not GetEventFlag(1035442705) or not GetEventFlag(1035442708))
    """State 1"""
    if GetEventFlag(1035449227):
        """State 2"""
        assert not IsMenuOpen(MenuType.Bonfire)
        """State 4"""
        # talk:30105415:"Never forget that feeling of agony."
        # talk:30105416:"For it is what binds you, to Luminary Mohg. To all of us."
        # talk:30105417:"Ha ha ha..."
        # talk:30105418:"You have the sweetest scream. My lambkin."
        assert t301006000_x31(text3=30105415, mode5=1)
    else:
        """State 3"""
        pass
    """State 6"""
    return 0

