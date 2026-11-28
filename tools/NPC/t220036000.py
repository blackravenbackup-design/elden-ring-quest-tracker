# -*- coding: utf-8 -*-
def t220036000_1():
    """State 0,1"""
    SetUpdateDistance(150)
    """State 2"""
    # actionbutton:6000:"Talk"
    t220036000_x6(flag1=3663, flag2=3661, flag3=3662, val1=20, val2=10, val3=12, val4=130, val5=130, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    def WhilePaused():
        GiveSpEffectToSelfIf(not GetEventFlag(1035539205), 9620)
    Quit()

def t220036000_1000():
    """State 0,2,3"""
    assert t220036000_x37()
    """State 1"""
    EndMachine(1000)
    Quit()

def t220036000_1001():
    """State 0,2,3"""
    assert t220036000_x38()
    """State 1"""
    EndMachine(1001)
    Quit()

def t220036000_1101():
    """State 0,2,3"""
    assert t220036000_x39()
    """State 1"""
    EndMachine(1101)
    Quit()

def t220036000_1102():
    """State 0,2,3"""
    t220036000_x40()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t220036000_1103():
    """State 0,2,3"""
    assert t220036000_x41()
    """State 1"""
    EndMachine(1103)
    Quit()

def t220036000_2000():
    """State 0,2,3"""
    assert t220036000_x42()
    """State 1"""
    EndMachine(2000)
    Quit()

def t220036000_x0(actionbutton1=_, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag5) or GetEventFlag(flag10) or GetEventFlag(flag11) or GetEventFlag(flag12) or
                GetEventFlag(flag13))
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag10) and not GetEventFlag(flag11)
            and not GetEventFlag(flag12) and not GetEventFlag(flag13))):
            pass
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t220036000_x1():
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

def t220036000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t220036000_x3(lot1=101720):
    """State 0,1"""
    # lot:101720:Jar
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t220036000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t220036000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t220036000_x1()
    else:
        """State 4,7"""
        call = t220036000_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t220036000_x1()
    """State 9"""
    return 0

def t220036000_x5():
    """State 0,1"""
    assert t220036000_x1()
    """State 2"""
    return 0

def t220036000_x6(flag1=3663, flag2=3661, flag3=3662, val1=20, val2=10, val3=12, val4=130, val5=130, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t220036000_x23(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t220036000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t220036000_x7(val1=20, val2=10, val3=12, val4=130, val5=130, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t220036000_x10(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t220036000_x14(val1=val1, z1=z1)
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
            call = t220036000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t220036000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t220036000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t220036000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t220036000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t220036000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t220036000_x9(flag1=3663, val2=10, val3=12):
    """State 0,8"""
    assert t220036000_x36()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t220036000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t220036000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t220036000_x10(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t220036000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t220036000_x0(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t220036000_x11(machine1=_, val6=_):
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

def t220036000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t220036000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t220036000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t220036000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t220036000_x13():
    """State 0,1"""
    assert t220036000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t220036000_x14(val1=20, z1=1):
    """State 0,2"""
    assert t220036000_x24()
    """State 1"""
    call = t220036000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t220036000_x26()
    """State 4"""
    return 0

def t220036000_x15():
    """State 0,1"""
    assert t220036000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t220036000_x16(val5=130):
    """State 0,1"""
    call = t220036000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t220036000_x27()
    """State 3"""
    return 0

def t220036000_x17():
    """State 0,1"""
    assert t220036000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t220036000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t220036000_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t220036000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t220036000_x29()
    """Unused"""
    """State 6"""
    return 0

def t220036000_x19():
    """State 0,2"""
    call = t220036000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t220036000_x20():
    """State 0,1"""
    assert t220036000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t220036000_x21():
    """State 0,1"""
    assert t220036000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t220036000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t220036000_x23(flag1=3663, flag2=3661, flag3=3662, val1=20, val2=10, val3=12, val4=130, val5=130, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t220036000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t220036000_x9(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t220036000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t220036000_x35() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t220036000_x24():
    """State 0,1"""
    assert t220036000_x25()
    """State 2"""
    return 0

def t220036000_x25():
    """State 0,1"""
    assert t220036000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t220036000_x26():
    """State 0,1"""
    call = t220036000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t220036000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t220036000_x27():
    """State 0,1"""
    call = t220036000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t220036000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t220036000_x28():
    """State 0,1"""
    call = t220036000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t220036000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t220036000_x29():
    """State 0,1"""
    call = t220036000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t220036000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t220036000_x30(text3=_, mode5=1):
    """State 0,4"""
    assert t220036000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t220036000_x31(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t220036000_x33() and CheckSpecificPersonTalkHasEnded(0)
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

def t220036000_x32(text1=_, mode3=1):
    """State 0,4"""
    assert t220036000_x33() and CheckSpecificPersonTalkHasEnded(0)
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

def t220036000_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t220036000_x34():
    """State 0,1"""
    assert t220036000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t220036000_x35():
    """State 0,1"""
    assert t220036000_x1()
    """State 2"""
    return 0

def t220036000_x36():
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

def t220036000_x37():
    """State 0,1,2"""
    def WhilePaused():
        RequestAnimation(20045, -1)
    assert t220036000_x43()
    """State 3"""
    return 0

def t220036000_x38():
    """State 0,1"""
    # talk:22081000:"A finer battle was never witnessed."
    # talk:22081001:"How do you fancy joining the lads inside, eh?"
    assert t220036000_x32(text1=22081000, mode3=1)
    """State 2"""
    return 0

def t220036000_x39():
    """State 0,2"""
    if not GetEventFlag(1043392711):
        """State 5"""
        # talk:22080000:"Ngh!"
        assert t220036000_x32(text1=22080000, mode3=1)
        """State 3"""
        SetEventFlag(1043392711, FlagState.On)
    elif not GetEventFlag(1043392715):
        """State 6"""
        # talk:22080100:"What are you playing at?"
        # talk:22080101:"This is no time for games!"
        assert t220036000_x32(text1=22080100, mode3=1)
        """State 1"""
        SetEventFlag(1043392715, FlagState.On)
    else:
        """State 4"""
        pass
    """State 7"""
    return 0

def t220036000_x40():
    """State 0,2"""
    if not GetEventFlag(1043399303):
        """State 3,5"""
        # talk:22080200:"Wait, I see. I see it now."
        # talk:22080201:"Humans all lose their wits, eventually."
        assert t220036000_x31(text2=22080200, flag9=1043399303, mode4=1) and CheckSpecificPersonTalkHasEnded(0)
        """State 6"""
        # talk:22080300:"Then there's nothing left to say, except..."
        # talk:22080301:"I am Iron Fist Alexander!"
        # talk:22080302:"The great jar warrior!"
        assert t220036000_x32(text1=22080300, mode3=1)
    else:
        """State 4"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 7"""
    return 0

def t220036000_x41():
    """State 0,1"""
    # talk:22082000:"How could this..."
    # talk:22082001:"Was my whole existence... just a crock?"
    assert t220036000_x32(text1=22082000, mode3=1)
    """State 2"""
    return 0

def t220036000_x42():
    """State 0,1"""
    assert t220036000_x44()
    """State 2"""
    return 0

def t220036000_x43():
    """State 0,5"""
    SetEventFlag(1043399313, FlagState.On)
    """State 4"""
    SetEventFlag(1035539204, FlagState.On)
    """State 1"""
    if not GetEventFlag(1035539205):
        """State 6"""
        # talk:22008100:"Nnngh!"
        # talk:22008101:"Ah, good sir, what business might you have in such a place as this?"
        # talk:22008102:"I hardly think you're here to temper yourself with flame, considering that fleshly form of yours."
        # talk:22008103:"Your timing though, is impeccable as ever!"
        # talk:22008104:"I've been making just the thing for you on my journey here."
        # talk:22008105:"Take it, I'm sure it'll suit you to a tee."
        assert t220036000_x30(text3=22008100, mode5=1)
        """State 2"""
        SetEventFlag(1035539205, FlagState.On)
        """State 3"""
        SetEventFlag(1035539209, FlagState.On)
        """State 9"""
        # lot:101720:Jar
        assert t220036000_x3(lot1=101720)
        """State 8"""
        # talk:22008110:"But oh, it's hardly more than lukewarm here."
        # talk:22008111:"I won't be able to temper my body such that it'll never crack again."
        # talk:22008112:"Perhaps I'll head eastward."
        # talk:22008113:"There's an old saying I've caught wind of."
        # talk:22008114:""Above the lofty clouds, the icy giant's peak doth soar, here lieth the flame of ruin, which ever burning roars.""
        assert t220036000_x30(text3=22008110, mode5=1)
    else:
        """State 7"""
        # talk:22008300:"Perhaps I'll head eastward."
        # talk:22008301:"There's an old saying I've caught wind of."
        # talk:22008302:""Above the lofty clouds, the icy giant's peak doth soar, here lieth the flame of ruin, which ever burning roars.""
        assert t220036000_x30(text3=22008300, mode5=1)
    """State 10"""
    return 0

def t220036000_x44():
    """State 0"""
    while True:
        """State 4"""
        # actionbutton:6271:"Talk"
        call = t220036000_x0(actionbutton1=6271, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                             flag4=6000)
        if call.Done() or call.Done():
            break
        elif (GetEventFlag(1035532702) and CheckSpecificPersonTalkHasEnded(0) and not GetEventFlag(1035539205)
              and not GetEventFlag(1043392711)):
            pass
        """State 2"""
        SetEventFlag(1035532702, FlagState.Off)
        """State 3"""
        SetEventFlag(1035539204, FlagState.On)
        """State 5"""
        # talk:22008000:"Ngh!"
        # talk:22008001:"Rnnngh!"
        # talk:22008002:"O mountain of fire! Bake me in your flames!"
        # talk:22008003:"Rrrrngh!"
        call = t220036000_x31(text2=22008000, flag9=1035532703, mode4=1)
        if call.Done():
            pass
        elif GetEventFlag(1035539205):
            """State 1"""
            pass
    """State 6"""
    return 0

