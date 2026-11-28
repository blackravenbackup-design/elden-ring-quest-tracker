# -*- coding: utf-8 -*-
def t220001300_1():
    """State 0"""
    assert GetEventFlag(13002710)
    """State 3"""
    # actionbutton:6000:"Talk"
    call = t220001300_x6(flag1=3663, flag2=3661, flag3=3662, val1=100, val2=100, val3=100, val4=100, val5=100,
                         actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1,
                         z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1)
    assert CheckSelfDeath()
    """State 2"""
    ForceEndTalk(0)
    """State 1"""
    Quit()

def t220001300_1000():
    """State 0,2,3"""
    assert t220001300_x37()
    """State 1"""
    EndMachine(1000)
    Quit()

def t220001300_1001():
    """State 0,2,3"""
    assert t220001300_x38()
    """State 1"""
    EndMachine(1001)
    Quit()

def t220001300_1101():
    """State 0,2,3"""
    assert t220001300_x39()
    """State 1"""
    EndMachine(1101)
    Quit()

def t220001300_1102():
    """State 0,2,3"""
    t220001300_x40()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t220001300_1103():
    """State 0,2,3"""
    assert t220001300_x41()
    """State 1"""
    EndMachine(1103)
    Quit()

def t220001300_2000():
    """State 0,2,3"""
    assert t220001300_x42()
    """State 1"""
    EndMachine(2000)
    Quit()

def t220001300_x0(actionbutton1=_, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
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

def t220001300_x1():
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

def t220001300_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t220001300_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t220001300_x4(val2=100, val3=100):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t220001300_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t220001300_x1()
    else:
        """State 4,7"""
        call = t220001300_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t220001300_x1()
    """State 9"""
    return 0

def t220001300_x5():
    """State 0,1"""
    assert t220001300_x1()
    """State 2"""
    return 0

def t220001300_x6(flag1=3663, flag2=3661, flag3=3662, val1=100, val2=100, val3=100, val4=100, val5=100, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t220001300_x23(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t220001300_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t220001300_x7(val1=100, val2=100, val3=100, val4=100, val5=100, actionbutton1=6000, flag4=6000, flag5=6001,
                  flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t220001300_x10(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t220001300_x14(val1=val1, z1=z1)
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
            call = t220001300_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t220001300_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t220001300_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t220001300_x8(val2=100, val3=100):
    """State 0,1"""
    call = t220001300_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t220001300_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t220001300_x9(flag1=3663, val2=100, val3=100):
    """State 0,8"""
    assert t220001300_x36()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t220001300_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t220001300_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t220001300_x10(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t220001300_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t220001300_x0(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t220001300_x11(machine1=_, val6=_):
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

def t220001300_x12(val2=100, val3=100):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t220001300_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t220001300_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t220001300_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t220001300_x13():
    """State 0,1"""
    assert t220001300_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t220001300_x14(val1=100, z1=1):
    """State 0,2"""
    assert t220001300_x24()
    """State 1"""
    call = t220001300_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t220001300_x26()
    """State 4"""
    return 0

def t220001300_x15():
    """State 0,1"""
    assert t220001300_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t220001300_x16(val5=100):
    """State 0,1"""
    call = t220001300_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t220001300_x27()
    """State 3"""
    return 0

def t220001300_x17():
    """State 0,1"""
    assert t220001300_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t220001300_x18(val2=100, val3=100):
    """State 0,5"""
    assert t220001300_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t220001300_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t220001300_x29()
    """Unused"""
    """State 6"""
    return 0

def t220001300_x19():
    """State 0,2"""
    call = t220001300_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t220001300_x20():
    """State 0,1"""
    assert t220001300_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t220001300_x21():
    """State 0,1"""
    assert t220001300_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t220001300_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t220001300_x23(flag1=3663, flag2=3661, flag3=3662, val1=100, val2=100, val3=100, val4=100, val5=100, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t220001300_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t220001300_x9(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t220001300_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t220001300_x35() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t220001300_x24():
    """State 0,1"""
    assert t220001300_x25()
    """State 2"""
    return 0

def t220001300_x25():
    """State 0,1"""
    assert t220001300_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t220001300_x26():
    """State 0,1"""
    call = t220001300_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t220001300_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t220001300_x27():
    """State 0,1"""
    call = t220001300_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t220001300_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t220001300_x28():
    """State 0,1"""
    call = t220001300_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t220001300_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t220001300_x29():
    """State 0,1"""
    call = t220001300_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t220001300_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t220001300_x30(text3=_, mode5=1):
    """State 0,4"""
    assert t220001300_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t220001300_x31(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t220001300_x33() and CheckSpecificPersonTalkHasEnded(0)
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

def t220001300_x32(text1=_, mode3=1):
    """State 0,4"""
    assert t220001300_x33() and CheckSpecificPersonTalkHasEnded(0)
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

def t220001300_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t220001300_x34():
    """State 0,1"""
    assert t220001300_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t220001300_x35():
    """State 0,1"""
    assert t220001300_x1()
    """State 2"""
    return 0

def t220001300_x36():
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

def t220001300_x37():
    """State 0,1"""
    if GetEventFlag(3665):
        """State 3"""
        assert t220001300_x43()
    elif GetEventFlag(3666):
        """State 4"""
        assert t220001300_x49()
    elif GetEventFlag(3667):
        """State 5"""
        def WhilePaused():
            RequestAnimation(20025, -1)
        assert t220001300_x50()
    elif GetEventFlag(3668):
        """State 6"""
        assert t220001300_x51()
    elif GetEventFlag(3669):
        """State 7"""
        assert t220001300_x52()
    elif GetEventFlag(3670):
        """State 8"""
        def WhilePaused():
            RequestAnimation(20045, -1)
        assert t220001300_x53()
    elif GetEventFlag(3671):
        """State 9"""
        assert t220001300_x54()
    else:
        """State 2"""
        pass
    """State 10"""
    return 0

def t220001300_x38():
    """State 0,1"""
    if not GetEventFlag(13009256):
        """State 2"""
        # talk:22081000:"A finer battle was never witnessed."
        # talk:22081001:"How do you fancy joining the lads inside, eh?"
        assert t220001300_x32(text1=22081000, mode3=1)
    else:
        """State 3"""
        # talk:22010200:"Good sir, I can't believe your heart was in it at all."
        assert t220001300_x32(text1=22010200, mode3=1)
    """State 4"""
    return 0

def t220001300_x39():
    """State 0,1"""
    if GetEventFlag(3665) and not GetEventFlag(1043399311):
        """State 2,10"""
        assert t220001300_x48()
    elif GetEventFlag(3669) and not GetEventFlag(1039449214):
        """State 3,11"""
        assert t220001300_x57()
    elif GetEventFlag(3671) and GetEventFlag(13009256):
        """State 5"""
        pass
    else:
        """State 4,7"""
        if not GetEventFlag(1043392711):
            """State 12"""
            # talk:22080000:"Ngh!"
            assert t220001300_x32(text1=22080000, mode3=1)
            """State 8"""
            SetEventFlag(1043392711, FlagState.On)
        elif not GetEventFlag(1043392715):
            """State 13"""
            # talk:22080100:"What are you playing at?"
            # talk:22080101:"This is no time for games!"
            assert t220001300_x32(text1=22080100, mode3=1)
            """State 6"""
            SetEventFlag(1043392715, FlagState.On)
        else:
            """State 9"""
            pass
    """State 14"""
    return 0

def t220001300_x40():
    """State 0,5"""
    if not GetEventFlag(13009256):
        """State 2"""
        if not GetEventFlag(1043399303):
            """State 3,10"""
            # talk:22080200:"Wait, I see. I see it now."
            # talk:22080201:"Humans all lose their wits, eventually."
            assert t220001300_x31(text2=22080200, flag9=1043399303, mode4=1) and CheckSpecificPersonTalkHasEnded(0)
            """State 11"""
            # talk:22080300:"Then there's nothing left to say, except..."
            # talk:22080301:"I am Iron Fist Alexander!"
            # talk:22080302:"The great jar warrior!"
            assert t220001300_x32(text1=22080300, mode3=1)
        else:
            """State 4"""
            pass
    else:
        """State 9"""
        if not GetEventFlag(13009261):
            """State 13"""
            # talk:22009105:"Then let us begin!"
            # talk:22009106:"I am the great jar warrior, Iron Fist Alexander!"
            # talk:22009107:"Lend me strength, O warriors within!"
            # talk:22009108:"Let us become one champion, together!"
            assert t220001300_x31(text2=22009105, flag9=13009261, mode4=1)
        else:
            """State 6"""
            assert GetDistanceToPlayer() < 10
            """State 7"""
            if not GetEventFlag(13002715):
                """State 12"""
                # talk:22009110:"I am the great jar warrior, Iron Fist Alexander!"
                # talk:22009111:"Lend me strength, O warriors within!"
                # talk:22009112:"Let us become one champion, together!"
                assert t220001300_x31(text2=22009110, flag9=13002715, mode4=1)
            else:
                """State 8"""
                pass
    """State 1"""
    Quit()
    """Unused"""
    """State 14"""
    return 0

def t220001300_x41():
    """State 0,1"""
    if not GetEventFlag(13009256):
        """State 3"""
        # talk:22082000:"How could this..."
        # talk:22082001:"Was my whole existence... just a crock?"
        assert t220001300_x32(text1=22082000, mode3=1)
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t220001300_x42():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(3665):
            """State 2"""
            call = t220001300_x46()
            if call.Done():
                break
            elif not GetEventFlag(3665):
                pass
        elif GetEventFlag(3669):
            """State 3"""
            call = t220001300_x55()
            if call.Done():
                break
            elif not GetEventFlag(3669):
                pass
        elif GetEventFlag(3670):
            """State 4"""
            call = t220001300_x58()
            if call.Done():
                break
            elif not GetEventFlag(3670):
                pass
        elif GetEventFlag(3671):
            """State 5"""
            call = t220001300_x61()
            if call.Done():
                break
            elif not GetEventFlag(3671):
                pass
        else:
            """State 6"""
            # actionbutton:6270:"Talk"
            call = t220001300_x0(actionbutton1=6270, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                                 flag4=6000)
            if call.Done():
                break
            elif GetEventFlag(3665) or GetEventFlag(3669) or GetEventFlag(3670) or GetEventFlag(3671):
                pass
    """State 7"""
    return 0

def t220001300_x43():
    """State 0,1"""
    if not GetEventFlag(1043399306):
        """State 2"""
        def WhilePaused():
            RequestAnimation(20032, -1)
        assert t220001300_x44()
    elif not GetEventFlag(1043399311):
        """State 3"""
        def WhilePaused():
            RequestAnimation(20032, -1)
        assert t220001300_x62()
    else:
        """State 4"""
        def WhilePaused():
            RequestAnimation(20025, -1)
        assert t220001300_x45()
    """State 5"""
    return 0

def t220001300_x44():
    """State 0,2"""
    if not GetEventFlag(1043399305):
        """State 13"""
        # talk:22000200:"Oh my stars I'm so happy to see you!"
        # talk:22000201:"I am Alexander, also known as the Iron Fist. And as you can see, I'm stuck here."
        # talk:22000202:"Please, can you help me out of this?"
        assert t220001300_x30(text3=22000200, mode5=1)
        """State 11"""
        SetEventFlag(1043392716, FlagState.On)
        """State 1"""
        SetEventFlag(1043399305, FlagState.On)
        """State 10"""
        SetEventFlag(1043399313, FlagState.On)
    else:
        """State 14"""
        # talk:22000900:"Ah, what's that look, good sir?"
        # talk:22000901:"Are you willing to help me out after all?"
        assert t220001300_x30(text3=22000900, mode5=1)
    """State 3"""
    ClearTalkListData()
    """State 7"""
    # action:22201000:"Help him out"
    AddTalkListData(1, 22201000, -1)
    # action:22201001:"Don't help"
    AddTalkListData(2, 22201001, -1)
    """State 6"""
    OpenConversationChoicesMenu(0)
    """State 8"""
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5"""
        SetEventFlag(1043399306, FlagState.On)
        """State 12"""
        GiveSpEffectToSelf(9743)
        """State 15"""
        # talk:22000230:"My thanks! A thousand thanks!"
        # talk:22000231:"Just give me a good smack from the rear, with something nice and big."
        # talk:22000232:"And I'll pop clean out. I'm sure!"
        # talk:22000233:"Don't dally. No no, there's no need to fret, I'm very well trained."
        # talk:22000234:"Give it your all, I say!"
        assert t220001300_x30(text3=22000230, mode5=1)
    elif GetTalkListEntryResult() == 2:
        """State 16"""
        # talk:22000800:"I see. More's the pity."
        # talk:22000801:"No no. I apologise. Don't you worry about a thing."
        # talk:22000802:"Despite my appearance, I am but a chip off a greater jar. I'll pop out eventually, just you wait."
        assert t220001300_x30(text3=22000800, mode5=1)
    else:
        """State 9"""
        pass
    """State 17"""
    return 0

def t220001300_x45():
    """State 0,1"""
    if not GetEventFlag(1043399307):
        """State 4"""
        # talk:22000600:"Ahh! Well played, good sir. Well played!"
        # talk:22000601:"Though that mighty wallop of yours almost spelt the end of me!"
        # talk:22000602:"Ha ha ha ha!"
        # talk:22000603:"Well, I'm out now, and that's what counts."
        # talk:22000604:"I thank you, and as a token of my appreciation, I'd like you to have this."
        assert t220001300_x30(text3=22000600, mode5=1)
        """State 2"""
        SetEventFlag(1043399307, FlagState.On)
        """State 6"""
        # lot:101700:Exalted Flesh
        assert t220001300_x3(lot1=101700)
    elif not GetEventFlag(1043399308):
        """State 5"""
        # talk:22000700:"Once again, the pleasure is mine. I am the warrior jar known as Alexander. Iron Fist Alexander, in fact."
        # talk:22000701:"I journey to the east, where I intend to further my education in the ways of war."
        # talk:22000702:"Beyond these lands lie the scarlet rot-blighted Caelid Wilds."
        # talk:22000703:"And upon their southern edge is Redmane Castle, in which a festival of combat is being held."
        # talk:22000704:"I'd heard whispers of such festivities before..."
        # talk:22000705:"Doesn't the notion set your breast aflutter!"
        # talk:22000706:"Ha ha ha ha!"
        assert t220001300_x30(text3=22000700, mode5=1)
        """State 3"""
        SetEventFlag(1043399308, FlagState.On)
    else:
        """State 7"""
        # talk:22001300:"I'm heading eastward."
        # talk:22001301:"To Redmane Castle on the southern edge of the scarlet rot-blighted Caelid Wilds."
        # talk:22001302:"I've heard there's to be a festival held there."
        assert t220001300_x30(text3=22001300, mode5=1)
    """State 8"""
    return 0

def t220001300_x46():
    """State 0,1"""
    if GetEventFlag(1043392716) or GetEventFlag(1043399306):
        """State 4"""
        # actionbutton:6270:"Talk"
        assert (t220001300_x0(actionbutton1=6270, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                flag4=6000))
    else:
        """State 2"""
        SetEventFlag(32009203, FlagState.Off)
        """State 3"""
        assert t220001300_x47()
    """State 5"""
    return 0

def t220001300_x47():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6270:"Talk"
        call = t220001300_x0(actionbutton1=6270, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                             flag4=6000)
        if call.Done() or call.Done():
            break
        elif (GetEventFlag(1043392712) and not GetEventFlag(1043392713) and CheckSpecificPersonTalkHasEnded(0)
              and not GetEventFlag(1043392716) and not GetEventFlag(1043392711)):
            pass
        """State 3"""
        # talk:22000100:"Hello-o? Can you hear me?"
        # talk:22000101:"Help me! I'm stuck!"
        # talk:22000102:"Hello? Hellooo! Anyone?"
        call = t220001300_x31(text2=22000100, flag9=1043392713, mode4=1)
        if call.Done():
            pass
        elif GetEventFlag(1043392716):
            """State 1"""
            pass
    """State 4"""
    return 0

def t220001300_x48():
    """State 0,9"""
    if GetEventFlag(1043399306):
        """State 5"""
        if True:
            """State 8"""
            if RelativeAngleBetweenTwoPlayersWithAxis(180) < 110:
                """State 3"""
                if not GetEventFlag(1043399311) and GetSelfHP() < 93:
                    """State 6"""
                    RequestAnimation(20034, -1)
                    """State 1"""
                    SetEventFlag(1043399312, FlagState.On)
                    """State 19"""
                    GiveSpEffectToSelf(9743)
                    """State 21"""
                    # talk:22000500:"Ahhh!"
                    assert t220001300_x31(text2=22000500, flag9=1043399311, mode4=1)
                    """State 17"""
                    SetEventFlag(1043392715, FlagState.Off)
                    SetEventFlag(1043392711, FlagState.Off)
                    """State 15"""
                    if not GetEventFlag(60828):
                        """State 14"""
                        # gesture:71:Triumphant Delight
                        AcquireGesture(71)
                        SetEventFlag(60828, FlagState.On)
                    else:
                        """State 16"""
                        pass
                elif GetWorkValue(0) > 2:
                    """State 18"""
                    pass
                elif GetWorkValue(0) > 1:
                    """State 4"""
                    SetWorkValue(0, 2)
                    """State 23"""
                    # talk:22000310:"Ouuch!"
                    assert t220001300_x32(text1=22000310, mode3=1)
                elif GetWorkValue(0) > 0:
                    """State 2"""
                    SetWorkValue(0, 1)
                    """State 7"""
                    SetEventFlag(1035532709, FlagState.On)
                    """State 22"""
                    # talk:22000300:"Ah!"
                    assert t220001300_x32(text1=22000300, mode3=1)
            else:
                """State 24"""
                # talk:22001200:"G-good gosh, stop, please! That's my face!"
                # talk:22001201:"Smack me from the other end! The other end!"
                assert t220001300_x32(text1=22001200, mode3=1)
        else:
            """State 20"""
            # talk:22000400:"S-stop please! That's a little too rough for me, friend."
            # talk:22000401:"You'll crack me in half, like that! A little more gently, gently, please."
            assert t220001300_x31(text2=22000400, flag9=1043399309, mode4=1)
    else:
        """State 10"""
        if not GetEventFlag(1043392711):
            """State 25"""
            # talk:22080000:"Ngh!"
            assert t220001300_x32(text1=22080000, mode3=1)
            """State 12"""
            SetEventFlag(1043392711, FlagState.On)
        elif not GetEventFlag(1043392715):
            """State 26"""
            # talk:22080100:"What are you playing at?"
            # talk:22080101:"This is no time for games!"
            assert t220001300_x32(text1=22080100, mode3=1)
            """State 13"""
            SetEventFlag(1043392715, FlagState.On)
        else:
            """State 11"""
            pass
    """State 27"""
    return 0

def t220001300_x49():
    """State 0,1"""
    if not GetEventFlag(32070560):
        """State 2"""
        def WhilePaused():
            RequestAnimation(20025, -1)
        assert t220001300_x63()
    else:
        """State 3"""
        def WhilePaused():
            RequestAnimation(20025, -1)
        assert t220001300_x64()
    """State 4"""
    return 0

def t220001300_x50():
    """State 0,2"""
    if not GetEventFlag(1051369255):
        """State 3"""
        if not GetEventFlag(1043399313):
            """State 5"""
            # talk:22004100:"Ah, if it isn't a Tarnished warrior."
            # talk:22004101:"I am the warrior jar, Iron Fist Alexander. The pleasure is mine."
            # talk:22004102:"Do you know for whom this festival is being held?"
            # talk:22004103:"Well, it is none other than General Radahn himself!"
            # talk:22004104:"To think, I could face a great champion of the Shattering, a demigod in the flesh..."
            # talk:22004105:"In truth I quiver at the thought, such is his frightful repute."
            # talk:22004106:"But! The fear simply assures me the ordeal is worth undertaking!"
            # talk:22004107:"Be sure to get a good vantage, my friend."
            # talk:22004108:"I, Iron Fist Alexander, do hereby vow to unflinchingly brave this ordeal."
            assert t220001300_x30(text3=22004100, mode5=1)
            """State 4"""
            SetEventFlag(1043399313, FlagState.On)
        else:
            """State 7"""
            # talk:22004000:"Ah, you came, how delightful!"
            # talk:22004001:"Indeed, I thought I might find you here."
            # talk:22004002:"By the by, do you know for whom this festival is being held?"
            # talk:22004003:"Well, it is none other than General Radahn himself!"
            # talk:22004004:"To think, I could face a great champion of the Shattering, a demigod in the flesh..."
            # talk:22004005:"In truth I quiver at the thought, such is his frightful repute."
            # talk:22004006:"But! The fear simply assures me the ordeal is worth undertaking!"
            # talk:22004007:"Now, be sure to get a good vantage, my friend."
            # talk:22004008:"I, Iron Fist Alexander, do hereby vow to unflinchingly brave this ordeal."
            assert t220001300_x30(text3=22004000, mode5=1)
        """State 1"""
        SetEventFlag(1051369255, FlagState.On)
    else:
        """State 6"""
        # talk:22004200:"Be sure to get a good vantage, my friend."
        # talk:22004201:"I, Iron Fist Alexander, do hereby vow to unflinchingly brave this ordeal."
        assert t220001300_x30(text3=22004200, mode5=1)
    """State 8"""
    return 0

def t220001300_x51():
    """State 0,5"""
    SetEventFlag(1043399313, FlagState.On)
    """State 2"""
    if not GetEventFlag(1051369265):
        """State 6"""
        # talk:22005000:"A-ah, hello there."
        # talk:22005001:"It was a battle marvellously fought. You are well and truly a champion, friend."
        # talk:22005002:"I, on the other hand, am nothing but a crock."
        # talk:22005003:"One hit was all it took to crack me, and for my insides to come spilling out..."
        # talk:22005004:"After that, I hid like a coward."
        # talk:22005005:"And as such, I can hardly stand to face one such as you."
        assert t220001300_x30(text3=22005000, mode5=1)
        """State 1"""
        SetEventFlag(1051369265, FlagState.On)
    elif not GetEventFlag(1051369266):
        """State 7"""
        # talk:22005100:"...But don't you think I've given up just yet."
        # talk:22005101:"As luck would have it, there's a veritable mountain of warriors' bodies right here."
        # talk:22005102:"If I can just squeeze this bunch down inside me, I'll be a mighty warrior again in no time."
        # talk:22005103:"And you know... The bodies found here are exceedingly fine."
        # talk:22005104:"Who could expect any less from the very warriors who fought in the Shattering, the greatest of all wars!"
        # talk:22005105:"Just you wait and see, friend. I'll grow even stronger!"
        # talk:22005106:"Just you wait, when next we meet!"
        # talk:22005107:"Heh heh..."
        assert t220001300_x30(text3=22005100, mode5=1)
        """State 3"""
        SetEventFlag(1051369266, FlagState.On)
    elif not GetEventFlag(1051369267):
        """State 8"""
        # talk:22005300:"The bodies found here are exceedingly fine."
        # talk:22005301:"Who could expect any less from the very warriors who fought in the Shattering, the greatest of all wars!"
        # talk:22005302:"Just you wait and see, friend. I'll grow even stronger!"
        # talk:22005303:"Just you wait, when next we meet!"
        # talk:22005304:"Heh heh..."
        assert t220001300_x30(text3=22005300, mode5=1)
        """State 4"""
        SetEventFlag(1051369267, FlagState.On)
    else:
        """State 9"""
        # talk:22005200:"Alright lads, I'm going to take you on a little journey."
        # talk:22005201:"You'll all be inside me, and be part of me."
        # talk:22005202:"From now on, we're all in it together."
        # talk:22005203:"So let's all of us dream big."
        assert t220001300_x30(text3=22005200, mode5=1)
    """State 10"""
    return 0

def t220001300_x52():
    """State 0,2"""
    SetEventFlag(1043399313, FlagState.On)
    """State 1"""
    if not GetEventFlag(1039449206):
        """State 3"""
        def WhilePaused():
            RequestAnimation(20032, -1)
        assert t220001300_x65()
    elif not GetEventFlag(1039449214):
        """State 4"""
        def WhilePaused():
            RequestAnimation(20032, -1)
        assert t220001300_x66()
    else:
        """State 5"""
        def WhilePaused():
            RequestAnimation(20025, -1)
        assert t220001300_x69()
    """State 6"""
    return 0

def t220001300_x53():
    """State 0,1"""
    if not GetEventFlag(1035539205):
        """State 4"""
        # talk:22008100:"Nnngh!"
        # talk:22008101:"Ah, good sir, what business might you have in such a place as this?"
        # talk:22008102:"I hardly think you're here to temper yourself with flame, considering that fleshly form of yours."
        # talk:22008103:"Your timing though, is impeccable as ever!"
        # talk:22008104:"I've been making just the thing for you on my journey here."
        # talk:22008105:"Take it, I'm sure it'll suit you to a tee."
        assert t220001300_x30(text3=22008100, mode5=1)
        """State 2"""
        SetEventFlag(1035539205, FlagState.On)
        """State 3"""
        SetEventFlag(1035539209, FlagState.On)
        """State 7"""
        # lot:101720:Jar
        assert t220001300_x3(lot1=101720)
        """State 6"""
        # talk:22008110:"But oh, it's hardly more than lukewarm here."
        # talk:22008111:"I won't be able to temper my body such that it'll never crack again."
        # talk:22008112:"Perhaps I'll head eastward."
        # talk:22008113:"There's an old saying I've caught wind of."
        # talk:22008114:""Above the lofty clouds, the icy giant's peak doth soar, here lieth the flame of ruin, which ever burning roars.""
        assert t220001300_x30(text3=22008110, mode5=1)
    else:
        """State 5"""
        # talk:22008300:"Perhaps I'll head eastward."
        # talk:22008301:"There's an old saying I've caught wind of."
        # talk:22008302:""Above the lofty clouds, the icy giant's peak doth soar, here lieth the flame of ruin, which ever burning roars.""
        assert t220001300_x30(text3=22008300, mode5=1)
    """State 8"""
    return 0

def t220001300_x54():
    """State 0,2"""
    SetEventFlag(1043399313, FlagState.On)
    """State 1"""
    if not GetEventFlag(13009258):
        """State 3"""
        def WhilePaused():
            RequestAnimation(20025, -1)
        assert t220001300_x59()
    else:
        """State 4"""
        def ExitPause():
            SetEventFlag(13009257, FlagState.On)
        assert t220001300_x60()
    """State 5"""
    return 0

def t220001300_x55():
    """State 0,1"""
    if GetEventFlag(1039449206) or GetEventFlag(1043392716):
        """State 2"""
        # actionbutton:6270:"Talk"
        assert (t220001300_x0(actionbutton1=6270, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                flag4=6000))
    else:
        """State 3"""
        assert t220001300_x56()
    """State 4"""
    return 0

def t220001300_x56():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6270:"Talk"
        call = t220001300_x0(actionbutton1=6270, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                             flag4=6000)
        if call.Done() or call.Done():
            break
        elif (GetEventFlag(1039442702) and not GetEventFlag(1039442703) and CheckSpecificPersonTalkHasEnded(0)
              and not GetEventFlag(1043392716) and not GetEventFlag(1043392711)):
            pass
        """State 3"""
        # talk:22006000:"Hello-o? Can you hear me?"
        # talk:22006001:"Help me! I'm stuck!"
        # talk:22006002:"Hello? Hellooo! Anyone?"
        call = t220001300_x31(text2=22006000, flag9=1039442703, mode4=1)
        if call.Done():
            pass
        elif GetEventFlag(1043392716):
            """State 1"""
            pass
    """State 4"""
    return 0

def t220001300_x57():
    """State 0,2"""
    if GetEventFlag(1039449206):
        """State 1"""
        if not GetEventFlag(1039449207):
            """State 7"""
            assert t220001300_x70()
        else:
            """State 8"""
            assert t220001300_x71()
    else:
        """State 3"""
        if not GetEventFlag(1043392711):
            """State 9"""
            # talk:22080000:"Ngh!"
            assert t220001300_x32(text1=22080000, mode3=1)
            """State 5"""
            SetEventFlag(1043392711, FlagState.On)
        elif not GetEventFlag(1043392715):
            """State 10"""
            # talk:22080100:"What are you playing at?"
            # talk:22080101:"This is no time for games!"
            assert t220001300_x32(text1=22080100, mode3=1)
            """State 6"""
            SetEventFlag(1043392715, FlagState.On)
        else:
            """State 4"""
            pass
    """State 11"""
    return 0

def t220001300_x58():
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6271:"Talk"
        call = t220001300_x0(actionbutton1=6271, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                             flag4=6000)
        if call.Done() or call.Done():
            break
        elif (GetEventFlag(1035532702) and CheckSpecificPersonTalkHasEnded(0) and not GetEventFlag(1035539205)
              and not GetEventFlag(1043392711)):
            pass
        """State 2"""
        SetEventFlag(1035532702, FlagState.Off)
        """State 4"""
        # talk:22008000:"Ngh!"
        # talk:22008001:"Rnnngh!"
        # talk:22008002:"O mountain of fire! Bake me in your flames!"
        # talk:22008003:"Rrrrngh!"
        call = t220001300_x31(text2=22008000, flag9=1035532703, mode4=1)
        if call.Done():
            pass
        elif GetEventFlag(1035539205):
            """State 1"""
            pass
    """State 5"""
    return 0

def t220001300_x59():
    """State 0,2"""
    if not GetEventFlag(13009255):
        """State 4"""
        if not GetEventFlag(13009259):
            """State 5"""
            # talk:22009200:"Ah, I see you've finally made it here yourself."
            # talk:22009201:"The city hanging in the air is slowly crumbling. What an incredible place we find ourselves."
            # talk:22009202:"But that aside, I can't believe you felled that giant. It was practically a god..."
            # talk:22009203:"I doubt there's another soul out there who could've done the same."
            # talk:22009204:"Of course I count myself, the great Alexander, among the many."
            # talk:22009205:"Which means, I've but one thing to ask of you."
            # talk:22009206:"Would you kindly undertake my ordeal?"
            # talk:22009207:"Come and tell me when you're ready."
            # talk:22009208:"I've been longing to fight a warrior as accomplished as you."
            assert t220001300_x30(text3=22009200, mode5=1)
        else:
            """State 7"""
            # talk:22009000:"Ah, I see you've finally made it here yourself."
            # talk:22009001:"The city hanging in the air is slowly crumbling. What an incredible place we find ourselves."
            # talk:22009002:"But that aside, you're certainly a force to be reckoned with, eh."
            # talk:22009003:"I doubt there's a single soul who could've handled that giant, other than you. It was practically a god..."
            # talk:22009004:"Of course I count myself, the great Alexander, among the many."
            # talk:22009005:"Which means, I've but one thing to ask of you."
            # talk:22009006:"Would you kindly undertake my ordeal?"
            # talk:22009007:"Come and tell me when you're ready."
            # talk:22009008:"I've been longing to fight a warrior as accomplished as you."
            assert t220001300_x30(text3=22009000, mode5=1)
        """State 1"""
        SetEventFlag(13009255, FlagState.On)
    else:
        """State 6"""
        # talk:22009100:"You are ready then, I take it?"
        assert t220001300_x30(text3=22009100, mode5=1)
        """State 3"""
        SetEventFlag(13009256, FlagState.On)
    """State 8"""
    return 0

def t220001300_x60():
    """State 0,1"""
    SetEventFlag(13009257, FlagState.On)
    """State 4"""
    # talk:22010100:"My thanks. I knew you were the stuff of champions."
    # talk:22010101:"It was a marvellous battle."
    # talk:22010102:"I implore you, take what I bequeath...from inside me..."
    # talk:22010103:"All vessels are destined to one day break."
    # talk:22010104:"But the great Alexander lived as a warrior to his last!"
    # talk:22010105:"Ha ha ha ha!"
    call = t220001300_x32(text1=22010100, mode3=1)
    if call.Done() and CheckSpecificPersonTalkHasEnded(0):
        pass
    elif GetDistanceToPlayer() > 50:
        """State 3"""
        SetEventFlag(13009260, FlagState.On)
    """State 2"""
    Quit()
    """Unused"""
    """State 5"""
    return 0

def t220001300_x61():
    """State 0"""
    while True:
        """State 4"""
        # actionbutton:6270:"Talk"
        call = t220001300_x0(actionbutton1=6270, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                             flag4=6000)
        if call.Done() or call.Done():
            break
        elif not GetEventFlag(13009258) and GetEventFlag(13002712):
            """State 3"""
            StopEventAnimWithoutForcingConversationEnd(0)
            """State 2"""
            SetEventFlag(13009258, FlagState.On)
            """State 1"""
            assert GetCurrentStateElapsedTime() > 5.5
            """State 5"""
            # talk:22010000:"As I suspected... Victory...was impossible."
            # talk:22010001:"This vessel...was found lacking..."
            assert t220001300_x32(text1=22010000, mode3=1)
    """State 6"""
    return 0

def t220001300_x62():
    """State 0,1"""
    if not GetEventFlag(1035532709):
        """State 2"""
        # talk:22001000:"Come on, give me a good smack from behind with something nice and big."
        # talk:22001001:"I'll pop clean out. I'm sure, of it!"
        assert t220001300_x30(text3=22001000, mode5=1)
    else:
        """State 3"""
        # talk:22001100:"Don't stop now, friend."
        # talk:22001101:"Just keeping clobbering away at the old behind!"
        # talk:22001102:"Put those doubts to rest, I'll be just fine. I'm very well trained."
        # talk:22001103:"Give it your all, I say!"
        assert t220001300_x30(text3=22001100, mode5=1)
    """State 4"""
    return 0

def t220001300_x63():
    """State 0,1"""
    if not GetEventFlag(32009205):
        """State 2"""
        if GetEventFlag(1043399313):
            """State 6"""
            # talk:22002000:"Oh, I hadn't expected to see your face again."
            # talk:22002001:"Are you heading to the festival of combat, too?"
            # talk:22002002:"Oh, no need to be coy with me."
            # talk:22002003:"Judging by the fine wallop you gave the old backside earlier, I would venture you're something of a warrior yourself."
            # talk:22002004:"The mere thought of such a festival gets the blood pumping, eh!"
            # talk:22002005:"Now, now, according to my calculations, passing through this road should lead us to the Caelid Wilds."
            # talk:22002006:"But however you slice it, it seems we've reached a dead end."
            # talk:22002007:"I'm sorry to have raised your hopes."
            # talk:22002008:"It seems my calculations must have been off..."
            assert t220001300_x30(text3=22002000, mode5=1)
        elif not GetEventFlag(1043399313):
            """State 7"""
            # talk:22002200:"Ah, if it isn't a Tarnished warrior."
            # talk:22002201:"Are you travelling my way?"
            # talk:22002202:"I'm heading to the festival at Redmane Castle, on the southern edge of the scarlet rot-blighted Caelid Wilds."
            # talk:22002203:"Oh, no need to be coy with me."
            # talk:22002204:"I can tell from your bearing you're skilled in the arts of combat."
            # talk:22002205:"Ah, yes, the mere thought of such a festival gets the blood pumping, eh!"
            # talk:22002206:"I am the warrior jar, Iron Fist Alexander."
            # talk:22002207:"And according to my calculations, passing through this road should lead us to the Caelid Wilds."
            # talk:22002208:"But however you slice it, it seems we've reached a dead end."
            assert t220001300_x30(text3=22002200, mode5=1)
            """State 4"""
            SetEventFlag(1043399313, FlagState.On)
        """State 3"""
        SetEventFlag(32009205, FlagState.On)
    else:
        """State 5"""
        # talk:22002100:"I was created to be a warrior vessel."
        # talk:22002101:"Many great warriors reside within me, ever dreaming of becoming a great champion."
        # talk:22002102:"It's my destiny. And the reason for which I quest."
        # talk:22002103:"It is my ordeal, you could say. To test myself, to better myself, to fell ever greater foes."
        # talk:22002104:"And then, one day, we'll be a single great champion. The greatest of them all!"
        # talk:22002105:"What do you think, eh? How do you rate my chances?"
        # talk:22002106:"Heh heh..."
        assert t220001300_x30(text3=22002100, mode5=1)
    """State 8"""
    return 0

def t220001300_x64():
    """State 0,1"""
    if not GetEventFlag(32009206):
        """State 2"""
        if GetEventFlag(1043399313) and not GetEventFlag(32009205):
            """State 6"""
            # talk:22003100:"...!"
            # talk:22003101:"The esteemed warrior. Where did you spring from?"
            # talk:22003102:"This was supposed to be a dead end, I'm sure of it."
            # talk:22003103:"What's going on here? A door, from thin air!"
            # talk:22003104:"Well, stranger things happen at sea, or so I'm told, but onward! To the Caelid Wilds."
            # talk:22003105:"Gosh, that dead-end had me rather stumped!"
            # talk:22003106:"Heh heh..."
            assert t220001300_x30(text3=22003100, mode5=1)
        elif GetEventFlag(1043399313) and GetEventFlag(32009205):
            """State 8"""
            # talk:22003000:"...!"
            # talk:22003001:"Good sir, where did you spring from?"
            # talk:22003002:"This was supposed to be a dead end, I'm sure of it."
            # talk:22003003:"What's going on here? A door, from thin air!"
            # talk:22003004:"Well, stranger things happen at sea, or so I'm told, but onward! To the Caelid Wilds."
            # talk:22003005:"I suppose my calculations were right all along. You should head this way as well, friend."
            # talk:22003006:"Heh heh..."
            assert t220001300_x30(text3=22003000, mode5=1)
        elif not GetEventFlag(1043399313):
            """State 7"""
            # talk:22003200:"...!"
            # talk:22003201:"Where did you spring from?"
            # talk:22003202:"This was supposed to be a dead end, I'm sure of it."
            # talk:22003203:"What's going on here? A door, from thin air!"
            # talk:22003204:"Well, stranger things happen at sea, or so I'm told, but onward I shall go."
            # talk:22003205:"I am the warrior jar, Iron Fist Alexander."
            # talk:22003206:"I was heading to Redmane Castle on the southern edge of the scarlet rot-blighted Caelid Wilds."
            # talk:22003207:"Where a festival is being held. Until I was stumped by that dead end!"
            # talk:22003208:"Heh heh..."
            assert t220001300_x30(text3=22003200, mode5=1)
            """State 4"""
            SetEventFlag(1043399313, FlagState.On)
        """State 3"""
        SetEventFlag(32009206, FlagState.On)
    else:
        """State 5"""
        # talk:22003300:"It's time I set off."
        # talk:22003301:"To the festival at Redmane Castle on the southern edge of the scarlet rot-blighted Caelid Wilds."
        # talk:22003302:"Doesn't the thought just set your heart aflutter!"
        assert t220001300_x30(text3=22003300, mode5=1)
    """State 9"""
    return 0

def t220001300_x65():
    """State 0,2"""
    if not GetEventFlag(1039449205):
        """State 10"""
        if not GetEventFlag(1043399306):
            """State 14"""
            # talk:22006900:"Ahh, hello! How nice it is to see a friendly face!"
            # talk:22006901:"As you can surmise, I've got myself stuck in a hole."
            # talk:22006902:"Would you mind helping me out?"
            assert t220001300_x30(text3=22006900, mode5=1)
        else:
            """State 18"""
            # talk:22006100:"Ahh, hello! How nice it is to see a friendly face!"
            # talk:22006101:"As you can surmise, I've got myself stuck in another hole."
            # talk:22006102:"Would you mind helping me out, again?"
            assert t220001300_x30(text3=22006100, mode5=1)
        """State 12"""
        SetEventFlag(1043392716, FlagState.On)
        """State 1"""
        SetEventFlag(1039449205, FlagState.On)
    else:
        """State 15"""
        # talk:22006500:"What's that look, good sir?"
        # talk:22006501:"Are you willing to help me out after all?"
        assert t220001300_x30(text3=22006500, mode5=1)
    """State 3"""
    ClearTalkListData()
    """State 7"""
    # action:22201000:"Help him out"
    AddTalkListData(1, 22201000, -1)
    # action:22201001:"Don't help"
    AddTalkListData(2, 22201001, -1)
    """State 6"""
    OpenConversationChoicesMenu(0)
    """State 8"""
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5"""
        SetEventFlag(1039449206, FlagState.On)
        """State 13"""
        GiveSpEffectToSelf(9743)
        """State 11"""
        if not GetEventFlag(1043399306):
            """State 16"""
            # talk:22014100:"My thanks! A thousand thanks!"
            # talk:22014101:"Just give me a good smack from the rear, with something nice and big."
            # talk:22014102:"And I'll pop clean out. I'm sure!"
            # talk:22014103:"Don't worry about my wound sustained at the festival."
            # talk:22014104:"I'm stuck back together good and proper!"
            # talk:22014105:"Just give it your all!"
            assert t220001300_x30(text3=22014100, mode5=1)
        else:
            """State 19"""
            # talk:22006113:"My thanks in advance, I know you're the man for the job!"
            # talk:22006114:"You know what to do, hm?"
            # talk:22006115:"Give me a good smack from behind with something nice and big."
            # talk:22006116:"Don't worry about my wound sustained at the festival."
            # talk:22006117:"I'm stuck back together good and proper!"
            # talk:22006118:"Just give it your all!"
            assert t220001300_x30(text3=22006113, mode5=1)
    elif GetTalkListEntryResult() == 2:
        """State 17"""
        # talk:22006400:"I see. More's the pity."
        # talk:22006401:"No no. I apologise. Don't you worry about a thing."
        # talk:22006402:"Despite my appearance, I am but a chip off a greater jar. I'll pop out eventually, just you wait."
        assert t220001300_x30(text3=22006400, mode5=1)
    else:
        """State 9"""
        pass
    """State 20"""
    return 0

def t220001300_x66():
    """State 0,1"""
    if not GetEventFlag(1039449211):
        """State 2"""
        assert t220001300_x67()
    else:
        """State 3"""
        assert t220001300_x68()
    """State 4"""
    return 0

def t220001300_x67():
    """State 0,1"""
    # talk:22006600:"Come on, give me a good smack from behind with something nice and big!"
    assert t220001300_x30(text3=22006600, mode5=1)
    """State 2"""
    return 0

def t220001300_x68():
    """State 0,1"""
    if GetEventFlag(1039449207):
        """State 4"""
        # talk:22013000:"By the gods you are a man of vision!"
        # talk:22013001:"This will have me as slippery as a toad."
        # talk:22013002:"I have a good feeling about this, my friend."
        # talk:22013003:"Right! Give me a good smack from behind with something nice and big!"
        assert t220001300_x30(text3=22013000, mode5=1)
    elif GetEventFlag(1039442704) and not GetEventFlag(1039442705):
        """State 5"""
        # talk:22014000:"Phew."
        # talk:22014001:"I thought I was apt to split in half..."
        # talk:22014002:"Mm, I can feel my lower half is stuck on something."
        # talk:22014003:"I don't think you can get me out just by hitting me, this time."
        # talk:22014004:"Hmm..."
        # talk:22014005:"Let's think... Perhaps there's a way to slide me out a little more smoothly..."
        # talk:22014006:"W-what if I could somehow be made slippery, or somesuch?"
        assert t220001300_x30(text3=22014000, mode5=1)
        """State 2"""
        SetEventFlag(1039442705, FlagState.On)
    elif not GetEventFlag(1039449208):
        """State 7"""
        # talk:22006700:"I can feel my lower half is stuck on something."
        # talk:22006701:"I don't think you can get me out just by hitting me, this time."
        # talk:22006702:"Hmm..."
        # talk:22006703:"Let's think... Perhaps there's a way to slide me out a little more smoothly..."
        # talk:22006704:"What if I could somehow be made slippery, or somesuch?"
        assert t220001300_x30(text3=22006700, mode5=1)
        """State 3"""
        SetEventFlag(1039449208, FlagState.On)
    else:
        """State 6"""
        # talk:22006800:"Hmm..."
        # talk:22006801:"Let's think... Perhaps there's a way to slide me out a little more smoothly..."
        # talk:22006802:"What if I could somehow be made slippery, or somesuch?"
        assert t220001300_x30(text3=22006800, mode5=1)
    """State 8"""
    return 0

def t220001300_x69():
    """State 0,1"""
    if not GetEventFlag(1039449209):
        """State 4"""
        # talk:22007200:"My thanks! To you and your razor-sharp wits."
        # talk:22007201:"As a token of my thanks, I'd like you to have this."
        assert t220001300_x30(text3=22007200, mode5=1) and CheckSpecificPersonTalkHasEnded(0)
        """State 2"""
        SetEventFlag(1039449209, FlagState.On)
        """State 6"""
        # lot:101710:Exalted Flesh
        assert t220001300_x3(lot1=101710)
        """State 8"""
        # talk:22007300:"Deary me, I'm oilier than a toad!"
        # talk:22007301:"There were countless oil jars back where I'm from, actually."
        # talk:22007302:"And now I know what it's like to be one of them!"
        # talk:22007303:"Heh heh..."
        assert t220001300_x30(text3=22007300, mode5=1)
    elif not GetEventFlag(1039449210):
        """State 5"""
        # talk:22007400:"Yes, indeed, I too have a home."
        # talk:22007401:"Though it is one to which I have vowed not to return."
        # talk:22007402:"So, I thought I might look out from atop the cliff, but as I drew closer and closer..."
        # talk:22007403:"Pow! Wouldn't you know it, I was perfectly stuck in that blasted hole."
        # talk:22007404:"I can feel the warriors inside admonishing me for my mawkishness."
        # talk:22007405:"To walk the path of champions, one cannot cleave to the past!"
        # talk:22007406:"I'm headed to the fiery mount in the north."
        # talk:22007407:"I can strengthen myself there, without fear of cracking this vessel."
        # talk:22007408:"I will forge myself anew in its flames!"
        assert t220001300_x30(text3=22007400, mode5=1)
        """State 3"""
        SetEventFlag(1039449210, FlagState.On)
    else:
        """State 7"""
        # talk:22007500:"I'm headed to the fiery mount in the north."
        # talk:22007501:"I can strengthen myself there, without fear of cracking this vessel."
        # talk:22007502:"I will forge myself anew in its flames!"
        assert t220001300_x30(text3=22007500, mode5=1)
    """State 9"""
    return 0

def t220001300_x70():
    """State 0,11"""
    if RelativeAngleBetweenTwoPlayersWithAxis(180) < 110:
        """State 5"""
        if not GetEventFlag(1039449211):
            """State 1"""
            if GetWorkValue(0) > 2 or GetSelfHP() < 95:
                """State 13"""
                # talk:22006300:"P-please! Wait. I have a terrible feeling about this!"
                # talk:22006301:"Would you stop hitting me for a minute!"
                assert t220001300_x31(text2=22006300, flag9=1039449211, mode4=1)
                """State 4"""
                SetWorkValue(0, 0)
            elif GetWorkValue(0) > 1:
                """State 12"""
                # talk:22006210:"Ouuch!"
                assert t220001300_x32(text1=22006210, mode3=1)
                """State 2"""
                SetWorkValue(0, 2)
            elif GetWorkValue(0) > 0:
                """State 14"""
                # talk:22006200:"Ah!"
                assert t220001300_x32(text1=22006200, mode3=1)
                """State 3"""
                SetWorkValue(0, 1)
        else:
            """State 6"""
            if GetWorkValue(0) > 4:
                """State 19"""
                # talk:22013500:"Argh!"
                assert t220001300_x31(text2=22013500, flag9=1039442704, mode4=1)
            elif GetWorkValue(0) > 3:
                """State 15"""
                # talk:22013400:"Argh! No!"
                # talk:22013401:"Stop, please!"
                # talk:22013402:"I beg! I beg of you!"
                assert t220001300_x32(text1=22013400, mode3=1)
                """State 10"""
                SetWorkValue(0, 4)
            elif GetWorkValue(0) > 2:
                """State 16"""
                # talk:22013300:"I'll break! I'll break before I'm out!"
                assert t220001300_x32(text1=22013300, mode3=1)
                """State 9"""
                SetWorkValue(0, 3)
            elif GetWorkValue(0) > 1:
                """State 17"""
                # talk:22013200:"My lower half is stuck on something down there!"
                assert t220001300_x32(text1=22013200, mode3=1)
                """State 8"""
                SetWorkValue(0, 2)
            elif GetWorkValue(0) > 0:
                """State 20"""
                # talk:22013100:"Argh! Cease! Please!"
                # talk:22013101:"Just stop a moment, I beg!"
                assert t220001300_x32(text1=22013100, mode3=1)
                """State 7"""
                SetWorkValue(0, 1)
    else:
        """State 18"""
        # talk:22001200:"G-good gosh, stop, please! That's my face!"
        # talk:22001201:"Smack me from the other end! The other end!"
        assert t220001300_x32(text1=22001200, mode3=1)
    """State 21"""
    return 0

def t220001300_x71():
    """State 0,6"""
    if RelativeAngleBetweenTwoPlayersWithAxis(180) < 110:
        """State 2"""
        if GetSelfHP() < 90 and GetWorkValue(1) > 1:
            """State 5"""
            RequestAnimation(20034, -1)
            """State 1"""
            SetEventFlag(1043399312, FlagState.On)
            """State 12"""
            GiveSpEffectToSelf(9743)
            """State 13"""
            # talk:22007100:"Nnngh!"
            assert t220001300_x31(text2=22007100, flag9=1039449214, mode4=1)
            """State 10"""
            SetEventFlag(1043392715, FlagState.Off)
            SetEventFlag(1043392711, FlagState.Off)
            """State 8"""
            if not GetEventFlag(60828):
                """State 7"""
                # gesture:71:Triumphant Delight
                AcquireGesture(71)
                SetEventFlag(60828, FlagState.On)
            else:
                """State 9"""
                pass
        elif GetWorkValue(1) > 2:
            """State 11"""
            pass
        elif GetWorkValue(1) > 1:
            """State 15"""
            # talk:22007010:"Nngh!"
            # talk:22007011:"Oh, yes!"
            # talk:22007012:"That's the ticket!"
            assert t220001300_x32(text1=22007010, mode3=1)
            """State 3"""
            SetWorkValue(1, 2)
        elif GetWorkValue(1) > 0:
            """State 14"""
            # talk:22007000:"Ngh!"
            assert t220001300_x32(text1=22007000, mode3=1)
            """State 4"""
            SetWorkValue(1, 1)
    else:
        """State 16"""
        # talk:22001200:"G-good gosh, stop, please! That's my face!"
        # talk:22001201:"Smack me from the other end! The other end!"
        assert t220001300_x32(text1=22001200, mode3=1)
    """State 17"""
    return 0

