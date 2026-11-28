# -*- coding: utf-8 -*-
def t348006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t348006000_x6(flag1=4183, flag2=4181, flag3=4182, val1=15, val2=10, val3=12, val4=35, val5=35, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    def WhilePaused():
        GiveSpEffectToSelfIf(GetEventFlag(4185) and not GetEventFlag(1050382715) and not GetEventFlag(1050389255),
                             9620)
    Quit()

def t348006000_1000():
    """State 0,2,3"""
    assert t348006000_x36()
    """State 1"""
    EndMachine(1000)
    Quit()

def t348006000_1001():
    """State 0,2,3"""
    assert t348006000_x37()
    """State 1"""
    EndMachine(1001)
    Quit()

def t348006000_1101():
    """State 0,2,3"""
    assert t348006000_x38()
    """State 1"""
    EndMachine(1101)
    Quit()

def t348006000_1102():
    """State 0,2,3"""
    t348006000_x39()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t348006000_1103():
    """State 0,2,3"""
    assert t348006000_x40()
    """State 1"""
    EndMachine(1103)
    Quit()

def t348006000_2000():
    """State 0,2,3"""
    assert t348006000_x41()
    """State 1"""
    EndMachine(2000)
    Quit()

def t348006000_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert GetEventFlag(flag5) or GetEventFlag(flag9) or GetEventFlag(flag10) or GetEventFlag(flag11) or GetEventFlag(flag12)
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag9) and not GetEventFlag(flag10)
            and not GetEventFlag(flag11) and not GetEventFlag(flag12))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t348006000_x1():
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

def t348006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t348006000_x3(lot1=103200):
    """State 0,1"""
    # lot:103200:Prosthesis-Wearer Heirloom
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t348006000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t348006000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t348006000_x1()
    else:
        """State 4,7"""
        call = t348006000_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t348006000_x1()
    """State 9"""
    return 0

def t348006000_x5():
    """State 0,1"""
    assert t348006000_x1()
    """State 2"""
    return 0

def t348006000_x6(flag1=4183, flag2=4181, flag3=4182, val1=15, val2=10, val3=12, val4=35, val5=35, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t348006000_x23(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t348006000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t348006000_x7(val1=15, val2=10, val3=12, val4=35, val5=35, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t348006000_x10(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t348006000_x14(val1=val1, z1=z1)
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
            call = t348006000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t348006000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t348006000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t348006000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t348006000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t348006000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t348006000_x9(flag1=4183, val2=10, val3=12):
    """State 0,8"""
    assert t348006000_x35()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t348006000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t348006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t348006000_x10(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t348006000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t348006000_x0(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t348006000_x11(machine1=_, val6=_):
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

def t348006000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t348006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t348006000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t348006000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t348006000_x13():
    """State 0,1"""
    assert t348006000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t348006000_x14(val1=15, z1=1):
    """State 0,2"""
    assert t348006000_x24()
    """State 1"""
    call = t348006000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t348006000_x26()
    """State 4"""
    return 0

def t348006000_x15():
    """State 0,1"""
    assert t348006000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t348006000_x16(val5=35):
    """State 0,1"""
    call = t348006000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t348006000_x27()
    """State 3"""
    return 0

def t348006000_x17():
    """State 0,1"""
    assert t348006000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t348006000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t348006000_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t348006000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t348006000_x29()
    """Unused"""
    """State 6"""
    return 0

def t348006000_x19():
    """State 0,2"""
    call = t348006000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t348006000_x20():
    """State 0,1"""
    assert t348006000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t348006000_x21():
    """State 0,1"""
    assert t348006000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t348006000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t348006000_x23(flag1=4183, flag2=4181, flag3=4182, val1=15, val2=10, val3=12, val4=35, val5=35, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t348006000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t348006000_x9(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t348006000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t348006000_x34() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t348006000_x24():
    """State 0,1"""
    assert t348006000_x25()
    """State 2"""
    return 0

def t348006000_x25():
    """State 0,1"""
    assert t348006000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t348006000_x26():
    """State 0,1"""
    call = t348006000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t348006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t348006000_x27():
    """State 0,1"""
    call = t348006000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t348006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t348006000_x28():
    """State 0,1"""
    call = t348006000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t348006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t348006000_x29():
    """State 0,1"""
    call = t348006000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t348006000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t348006000_x30(text2=_, mode4=1):
    """State 0,4"""
    assert t348006000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t348006000_x31(text1=_, mode3=1):
    """State 0,4"""
    assert t348006000_x32() and CheckSpecificPersonTalkHasEnded(0)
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

def t348006000_x32():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t348006000_x33():
    """State 0,1"""
    assert t348006000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t348006000_x34():
    """State 0,1"""
    assert t348006000_x1()
    """State 2"""
    return 0

def t348006000_x35():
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

def t348006000_x36():
    """State 0,1"""
    if GetEventFlag(4185):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t348006000_x43()
    elif GetEventFlag(4186):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t348006000_x44()
    elif GetEventFlag(4187):
        """State 5"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t348006000_x46()
    elif GetEventFlag(4188):
        """State 6"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t348006000_x47()
    elif GetEventFlag(4189):
        """State 9"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t348006000_x54()
    elif GetEventFlag(4190):
        """State 7"""
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t348006000_x56()
    elif GetEventFlag(4191):
        """State 8"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t348006000_x58()
    else:
        """State 2"""
        pass
    """State 10"""
    return 0

def t348006000_x37():
    """State 0,1"""
    if not GetEventFlag(4185):
        """State 2"""
        # talk:34880300:"I will not forget what you did for me."
        # talk:34880301:"But this day marks our farewell."
        assert t348006000_x31(text1=34880300, mode3=1)
    else:
        pass
    """State 3"""
    return 0

def t348006000_x38():
    """State 0,5"""
    if not GetEventFlag(4185):
        """State 1"""
        if not GetEventFlag(1050382711):
            """State 3"""
            SetEventFlag(1050382711, FlagState.On)
            """State 6"""
            # talk:34880000:"Ugh."
            assert t348006000_x31(text1=34880000, mode3=1)
        elif not GetEventFlag(1050382712):
            """State 4"""
            SetEventFlag(1050382712, FlagState.On)
            """State 7"""
            # talk:34880100:"Is there something wrong?"
            # talk:34880101:"Please, cease this at once."
            assert t348006000_x31(text1=34880100, mode3=1)
        else:
            """State 2"""
            pass
    else:
        pass
    """State 8"""
    return 0

def t348006000_x39():
    """State 0,5"""
    if not GetEventFlag(4185):
        """State 2"""
        if not GetEventFlag(1050389253):
            """State 3"""
            SetEventFlag(1050389253, FlagState.On)
            """State 6"""
            # talk:34880200:"Why are you doing this?"
            # talk:34880201:"Now you've forced my hand."
            assert t348006000_x31(text1=34880200, mode3=1)
        else:
            """State 4"""
            pass
    else:
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 7"""
    return 0

def t348006000_x40():
    """State 0,1"""
    if not GetEventFlag(4185):
        """State 2"""
        # talk:34880400:"I did not imagine it ending like this."
        # talk:34880401:"But I will not forget what you have done."
        assert t348006000_x31(text1=34880400, mode3=1)
    else:
        pass
    """State 3"""
    return 0

def t348006000_x41():
    """State 0"""
    while True:
        """State 1"""
        if not GetEventFlag(4185):
            """State 2"""
            # actionbutton:6000:"Talk"
            call = t348006000_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                                 flag4=6000)
            if call.Done():
                break
            elif GetEventFlag(4185):
                pass
        else:
            """State 3"""
            assert t348006000_x48()
            break
    """State 4"""
    return 0

def t348006000_x42():
    """State 0,1"""
    if not GetEventFlag(1050389256):
        """State 4"""
        # talk:34800200:"Ngh... W-who's there?"
        # talk:34800201:"Well, it matters not. If you are wise, you will leave, immediately."
        # talk:34800202:"My flesh writhes with scarlet rot."
        # talk:34800203:"It is a curse. Not to be meddled with by man."
        assert t348006000_x30(text2=34800200, mode4=1)
        """State 2"""
        SetEventFlag(1050389256, FlagState.On)
    else:
        """State 5"""
        # talk:34800300:"If you are wise, you will leave, immediately."
        # talk:34800301:"My flesh writhes with scarlet rot."
        assert t348006000_x30(text2=34800300, mode4=1)
    """State 3"""
    SetEventFlag(1050382715, FlagState.On)
    """State 6"""
    return 0

def t348006000_x43():
    """State 0,1"""
    if not GetEventFlag(1050382718):
        """State 2"""
        assert t348006000_x42()
        """State 3"""
        def ExitPause():
            SetEventFlagIf(GetEventFlag(1050389255), 1050382718, FlagState.On)
            RequestAnimationIf(GetEventFlag(1050389255), 90201, -1)
        assert t348006000_x60()
    else:
        """State 4"""
        assert t348006000_x61()
    """State 5"""
    return 0

def t348006000_x44():
    """State 0,1"""
    assert t348006000_x45()
    """State 2"""
    return 0

def t348006000_x45():
    """State 0,1"""
    if not GetEventFlag(1050389257):
        """State 4"""
        # talk:34802000:"I...hoped to see you again."
        # talk:34802001:"My apologies, for when last we met. I fainted before I could even thank you."
        # talk:34802002:"Everything is as you said. Since inserting the needle, the scarlet rot has ceased to writhe."
        # talk:34802003:"Even the nightmares have abated... And now, though I can scarcely believe it myself, I can move as I please."
        # talk:34802004:"Not that I could ever truly repay you,"
        # talk:34802005:"but I would like you to have this, by way of thanks. A token, though it is."
        assert t348006000_x30(text2=34802000, mode4=1)
        """State 2"""
        SetEventFlag(1050389257, FlagState.On)
        """State 7"""
        # lot:103200:Prosthesis-Wearer Heirloom
        assert t348006000_x3(lot1=103200)
    elif not GetEventFlag(1050389258):
        """State 5"""
        # talk:34802100:"I'm considering leaving. On a journey."
        # talk:34802101:"With the needle buried in my flesh, I've started to recall, but dimly..."
        # talk:34802102:"My destiny..."
        # talk:34802103:"It's all thanks to you."
        # talk:34802104:"My name is Millicent. I pray fate permits us meet again."
        assert t348006000_x30(text2=34802100, mode4=1)
        """State 3"""
        SetEventFlag(1050389258, FlagState.On)
    else:
        """State 6"""
        # talk:34802200:"I'm considering leaving. On a journey."
        # talk:34802201:"With the needle buried in my flesh, I've started to recall, but dimly..."
        # talk:34802202:"My destiny..."
        assert t348006000_x30(text2=34802200, mode4=1)
    """State 8"""
    return 0

def t348006000_x46():
    """State 0,1"""
    if GetEventFlag(1050389265):
        """State 2"""
        assert t348006000_x49()
    elif GetEventFlag(1038519255) and not GetEventFlag(1038519257):
        """State 3"""
        assert t348006000_x50()
    else:
        """State 4"""
        assert t348006000_x51()
    """State 5"""
    return 0

def t348006000_x47():
    """State 0,1"""
    assert t348006000_x53()
    """State 2"""
    return 0

def t348006000_x48():
    """State 0"""
    while True:
        """State 4"""
        # actionbutton:6000:"Talk"
        call = t348006000_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                             flag4=6000)
        if call.Done():
            break
        elif (not GetEventFlag(1050382715) and not GetEventFlag(1050389255) and GetEventFlag(1050382713) and GetDistanceToPlayer()
              < 30):
            """State 5"""
            # talk:34800100:"Ah...ahh..."
            call = t348006000_x31(text1=34800100, mode3=1)
            if call.Done():
                """State 6"""
                # actionbutton:6000:"Talk"
                call = t348006000_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                                     flag4=6000)
                if call.Done():
                    break
                elif CheckSpecificPersonTalkHasEnded(0) and GetCurrentStateElapsedTime() > 20:
                    pass
            elif GetEventFlag(1050382715):
                """State 1"""
                pass
        elif GetDistanceToPlayer() > 15 and GetEventFlag(1050382719):
            """State 2"""
            RequestAnimation(90301, -1)
            """State 3"""
            SetEventFlag(1050382719, FlagState.Off)
    """State 7"""
    return 0

def t348006000_x49():
    """State 0,2"""
    if not GetEventFlag(1050389266):
        """State 4"""
        # talk:34802500:"Oh, hello again."
        # talk:34802501:"Something about this place felt familiar to me."
        # talk:34802502:"So I decided to pay a visit, hoping to find someone here."
        # talk:34802503:"But I've only found emptiness."
        # talk:34802504:"Perhaps before my departure, I needed someone to say farewell to."
        assert t348006000_x30(text2=34802500, mode4=1)
        """State 1"""
        SetEventFlag(1050389266, FlagState.On)
        """State 3"""
        SetEventFlag(1042559206, FlagState.On)
        SetEventFlag(1042559207, FlagState.Off)
        SetEventFlag(1042559208, FlagState.Off)
        SetEventFlag(1042559209, FlagState.Off)
    else:
        """State 5"""
        # talk:34802600:"Well, never mind that."
        # talk:34802601:"I must focus on my journey, for which I have you to thank."
        # talk:34802602:"I must stay strong."
        assert t348006000_x30(text2=34802600, mode4=1)
    """State 6"""
    return 0

def t348006000_x50():
    """State 0,1"""
    if not GetEventFlag(1038519256):
        """State 4"""
        # talk:34803000:"Ah. We meet again."
        # talk:34803001:"In truth, it's been smooth sailing, for me."
        # talk:34803002:"The scarlet rot has stilled, since last we met."
        # talk:34803003:"As such, I've been able to continue my journey."
        # talk:34803004:"Though rather vexingly,"
        # talk:34803005:"I realise that if I still had my sword arm,"
        # talk:34803006:"I could have aided you in battle."
        assert t348006000_x30(text2=34803000, mode4=1)
        """State 2"""
        SetEventFlag(1038519256, -1)
    elif not GetEventFlag(1038519258):
        """State 5"""
        # talk:34803100:"Now, I'm tracing the path Malenia took,"
        # talk:34803101:"after unleashing the power of the scarlet rot, during her battle with General Radahn, in the Caelid Wilds."
        # talk:34803102:"I should like to meet her, this vanished woman."
        # talk:34803103:"I think she's in the north."
        # talk:34803104:"In the lands that lie beyond the Erdtree."
        assert t348006000_x30(text2=34803100, mode4=1)
        """State 3"""
        SetEventFlag(1038519258, -1)
    else:
        """State 7"""
        # talk:34803500:"Now, I'm tracing the path Malenia took."
        # talk:34803501:"She's passed into to the lands that lie beyond the Erdtree."
        assert t348006000_x30(text2=34803500, mode4=1)
    """State 6"""
    assert t348006000_x52()
    """State 8"""
    return 0

def t348006000_x51():
    """State 0,1"""
    # talk:34803300:"If the arm serves well enough,"
    # talk:34803301:"It might be possible for me to wield a sword again."
    # talk:34803302:"Perhaps, then, I can aid you in battle."
    assert t348006000_x30(text2=34803300, mode4=1)
    """State 2"""
    return 0

def t348006000_x52():
    """State 0,7"""
    # goods:8977:Valkyrie's Prosthesis
    if ComparePlayerInventoryNumber(ItemType.Goods, 8977, CompareType.GreaterOrEqual, 1, False):
        """State 1"""
        ClearPreviousMenuSelection()
        ClearTalkListData()
        """State 2"""
        # action:23481002:"Give the Valkyrie's Prosthesis"
        AddTalkListData(1, 23481002, -1)
        # action:23481001:"Don't give it"
        AddTalkListData(2, 23481001, -1)
        """State 3"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 10"""
            # talk:34803200:"Are you..."
            # talk:34803201:"Giving me this arm?"
            # talk:34803202:"I thank you."
            # talk:34803203:"I am in your debt, yet again."
            # talk:34803204:"I think, If the arm serves well enough,"
            # talk:34803205:"It might be possible for me to wield a sword again."
            assert t348006000_x30(text2=34803200, mode4=1)
            """State 6"""
            SetEventFlag(1038519257, FlagState.On)
            """State 9"""
            SetEventFlag(1042559206, FlagState.Off)
            SetEventFlag(1042559207, FlagState.On)
            SetEventFlag(1042559208, FlagState.On)
            SetEventFlag(1042559209, FlagState.On)
            """State 8"""
            # goods:8977:Valkyrie's Prosthesis
            PlayerEquipmentQuantityChange(ItemType.Goods, 8977, -1)
        else:
            """State 5"""
            pass
    else:
        pass
    """State 11"""
    return 0

def t348006000_x53():
    """State 0,1"""
    if not GetEventFlag(1042559205) and GetEventFlag(1042559204):
        """State 3"""
        # talk:34804000:"Ah, we meet yet again."
        # talk:34804001:"The arm you gave me truly is a thing of wonder."
        # talk:34804002:"It feels just like my own, even handling a sword."
        # talk:34804003:"Perhaps it is foolish to say this to you of all people, but I am sure of my skill with the sword."
        # talk:34804004:"Thus, I would have you call upon me in battle again, should you ever have the need."
        assert t348006000_x30(text2=34804000, mode4=1)
        """State 2"""
        Label('L0')
        SetEventFlag(1042559205, FlagState.On)
    elif not GetEventFlag(1042559205) and not GetEventFlag(1042559204):
        """State 4"""
        # talk:34804100:"Ah, we meet yet again."
        # talk:34804101:"The arm you gave me truly is a thing of wonder."
        # talk:34804102:"It feels just like my own, even handling a sword."
        # talk:34804103:"Perhaps it is foolish to say this to you of all people, but I am sure of my skill with the sword."
        # talk:34804104:"Thus, I would have you call upon me in battle, should you ever have the need."
        assert t348006000_x30(text2=34804100, mode4=1)
        Goto('L0')
    else:
        """State 5"""
        # talk:34804200:"I would have you call upon me in battle, should you ever have the need."
        # talk:34804201:"It is the only way that I can express my thanks."
        assert t348006000_x30(text2=34804200, mode4=1)
    """State 6"""
    return 0

def t348006000_x54():
    """State 0,1"""
    assert t348006000_x55()
    """State 2"""
    return 0

def t348006000_x55():
    """State 0,1"""
    if not GetEventFlag(1051569255):
        """State 4"""
        # talk:34805000:"To think we'd meet in such a place..."
        # talk:34805001:"What could your purpose possibly..."
        # talk:34805002:"No, I know well enough who you are, and what I know is good enough for me."
        # talk:34805003:"Call upon me again in battle, should you have the need."
        assert t348006000_x30(text2=34805000, mode4=1)
        """State 2"""
        SetEventFlag(1051569255, FlagState.On)
    elif not GetEventFlag(1051569256):
        """State 5"""
        # talk:34805100:"I'm searching for a fort to the north of the ruins."
        # talk:34805101:"I heard the master of the fort was given a medallion that allowed him to visit the Haligtree."
        # talk:34805102:"Indeed, I believe that is where Malenia will be found."
        # talk:34805103:"The Haligtree is hidden somewhere in these Northern lands."
        assert t348006000_x30(text2=34805100, mode4=1)
        """State 3"""
        SetEventFlag(1051569256, FlagState.On)
    else:
        """State 6"""
        # talk:34805200:"I'm searching for a fort to the north of the ruins."
        # talk:34805201:"I heard the master of the fort was given a medallion that allowed him to visit the Haligtree."
        assert t348006000_x30(text2=34805200, mode4=1)
    """State 7"""
    return 0

def t348006000_x56():
    """State 0,1"""
    assert t348006000_x57()
    """State 2"""
    return 0

def t348006000_x57():
    """State 0,1"""
    if not GetEventFlag(15009205):
        """State 4"""
        # talk:34806000:"Again we meet."
        # talk:34806001:"I can only surmise our purposes are aligned."
        # talk:34806002:"In which case, allow me to explain myself."
        # talk:34806003:"I am of Malenia's blood."
        # talk:34806004:"But in what capacity I know not. I could be sister, daughter, or an offshoot…"
        # talk:34806005:"Whatever the case though, I am certain of a kinship between us."
        assert t348006000_x30(text2=34806000, mode4=1)
        """State 2"""
        SetEventFlag(15009205, FlagState.On)
    elif not GetEventFlag(15009206):
        """State 5"""
        # talk:34806100:"There is something I must return to Malenia."
        # talk:34806101:"The will that was once her own."
        # talk:34806102:"The dignity, the sense of self, that allowed her to resist the call of the scarlet rot."
        # talk:34806103:"The pride she abandoned, to meet Radahn's measure."
        assert t348006000_x30(text2=34806100, mode4=1)
        """State 3"""
        SetEventFlag(15009206, FlagState.On)
    else:
        """State 6"""
        # talk:34806200:"There is something I must return to Malenia."
        # talk:34806201:"The will that was once her own."
        # talk:34806202:"The dignity, the sense of self, that allowed her to resist the call of the scarlet rot."
        assert t348006000_x30(text2=34806200, mode4=1)
    """State 7"""
    return 0

def t348006000_x58():
    """State 0,1"""
    assert t348006000_x59()
    """State 2"""
    return 0

def t348006000_x59():
    """State 0,1"""
    if not GetEventFlag(15009207):
        """State 5"""
        # talk:34807000:"Oh, hello."
        # talk:34807001:"Thank you for lending your hand."
        # talk:34807002:"Without your help, I could not have defeated that quartet."
        # talk:34807003:"I feel as if I've been in your debt from beginning to end."
        # talk:34807004:"Thank you. With your help, I was able to live as my own person, if only in passing."
        assert t348006000_x30(text2=34807000, mode4=1)
        """State 2"""
        SetEventFlag(15009207, FlagState.On)
    elif not GetEventFlag(15009210):
        """State 6"""
        # talk:34807100:"But this is where things end."
        # talk:34807101:"I pause to even tell you, but..."
        # talk:34807102:"I took out the needle myself."
        # talk:34807103:"Tell whoever put you up to this."
        # talk:34807104:"That if I am to flower into something other than myself,"
        # talk:34807105:"I would rather rot into nothingness as I am."
        assert t348006000_x30(text2=34807100, mode4=1)
        """State 3"""
        SetEventFlag(15009210, FlagState.On)
    else:
        """State 7"""
        # talk:34807200:"Please, let me pass alone."
        # talk:34807201:"The scarlet rot writhes now, worse than ever."
        # talk:34807202:"Soon, I won't be more than a mound of flesh."
        # talk:34807203:"Curse-laden. Untouchable."
        # talk:34807204:"I wouldn't want such a thing to bring you harm."
        assert t348006000_x30(text2=34807200, mode4=1)
        """State 4"""
        SetEventFlag(15009211, FlagState.On)
    """State 8"""
    return 0

def t348006000_x60():
    """State 0,8"""
    # goods:8976:Unalloyed Gold Needle
    if ComparePlayerInventoryNumber(ItemType.Goods, 8976, CompareType.GreaterOrEqual, 1, False):
        """State 1"""
        ClearPreviousMenuSelection()
        ClearTalkListData()
        """State 2"""
        # action:23481000:"Give an Unalloyed Gold Needle"
        AddTalkListData(1, 23481000, -1)
        # action:23481001:"Don't give it"
        AddTalkListData(2, 23481001, -1)
        """State 3"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 12"""
            SetEventFlag(1050382719, FlagState.On)
            """State 14"""
            # talk:34801000:"You ask that I stab myself with the needle..."
            # talk:34801001:"To quell the scarlet rot?"
            # talk:34801002:"But...how?"
            # talk:34801003:"..."
            # talk:34801004:"Never mind. I've decided."
            # talk:34801005:"I would rather trust you,"
            # talk:34801006:"than simply continue to spoil from within."
            # talk:34801007:"Would you mind...averting your eyes for a moment?"
            assert t348006000_x30(text2=34801000, mode4=1)
            """State 13"""
            SetEventFlag(1050382719, FlagState.Off)
            """State 7"""
            SetEventFlag(1050382716, FlagState.On)
            """State 6"""
            SetEventFlag(1050389255, FlagState.On)
            """State 11"""
            SetEventFlag(1050389259, FlagState.Off)
            """State 9"""
            # goods:8976:Unalloyed Gold Needle
            PlayerEquipmentQuantityChange(ItemType.Goods, 8976, -1)
            assert GetEventFlag(1050382717)
            """State 10"""
            assert GetCurrentStateElapsedTime() > 0.8
            """State 15"""
            # talk:34801115:"Well. That was easier than expected."
            # talk:34801116:"But...why do I feel so..."
            assert t348006000_x30(text2=34801115, mode4=1)
        else:
            """State 5"""
            pass
    else:
        pass
    """State 16"""
    return 0

def t348006000_x61():
    """State 0,1"""
    # talk:34801200:"..."
    assert t348006000_x30(text2=34801200, mode4=1)
    """State 2"""
    return 0

