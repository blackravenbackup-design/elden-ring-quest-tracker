# -*- coding: utf-8 -*-
def t988006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t988006000_x5(flag9=3503, flag10=3501, flag11=3502, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode2=1, mode3=1)
    Quit()

def t988006000_1000():
    """State 0,2,3"""
    assert t988006000_x41()
    """State 1"""
    EndMachine(1000)
    Quit()

def t988006000_1001():
    """State 0,2,3"""
    assert t988006000_x46()
    """State 1"""
    EndMachine(1001)
    Quit()

def t988006000_1101():
    """State 0,2,3"""
    assert t988006000_x43()
    """State 1"""
    EndMachine(1101)
    Quit()

def t988006000_1102():
    """State 0,2,3"""
    t988006000_x44()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t988006000_1103():
    """State 0,2,3"""
    assert t988006000_x45()
    """State 1"""
    EndMachine(1103)
    Quit()

def t988006000_2000():
    """State 0,2,3"""
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    assert t988006000_x40()
    """State 1"""
    EndMachine(2000)
    Quit()

def t988006000_x0(actionbutton1=6000, flag13=_, flag17=6000, flag18=6000, flag19=6000, flag20=6000, flag12=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag13) or GetEventFlag(flag17) or GetEventFlag(flag18) or GetEventFlag(flag19) or
                GetEventFlag(flag20))
        """State 4"""
        assert not GetEventFlag(flag12)
        """State 2"""
        if (GetEventFlag(flag12) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag13) and not GetEventFlag(flag17) and not GetEventFlag(flag18)
            and not GetEventFlag(flag19) and not GetEventFlag(flag20))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t988006000_x1():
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

def t988006000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t988006000_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t988006000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t988006000_x1()
    else:
        """State 4,7"""
        call = t988006000_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t988006000_x1()
    """State 9"""
    return 0

def t988006000_x4():
    """State 0,1"""
    assert t988006000_x1()
    """State 2"""
    return 0

def t988006000_x5(flag9=3503, flag10=3501, flag11=3502, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode2=1, mode3=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t988006000_x22(flag9=flag9, flag10=flag10, flag11=flag11, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag12=flag12, flag13=flag13, flag14=flag14,
                              flag15=flag15, flag16=flag16, z1=z1, z2=z2, z3=z3, z4=z4, mode2=mode2, mode3=mode3)
        assert IsClientPlayer()
        """State 1"""
        call = t988006000_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t988006000_x6(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag12=6000, flag13=6001, flag14=6000,
                  flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode2=1, mode3=1):
    """State 0"""
    while True:
        """State 2"""
        call = t988006000_x9(actionbutton1=actionbutton1, flag12=flag12, flag13=flag13, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t988006000_x13(val1=val1, z1=z1)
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
        elif GetEventFlag(flag16):
            Goto('L0')
        elif GetEventFlag(flag14) and not GetEventFlag(flag15) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t988006000_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t988006000_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t988006000_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t988006000_x7(val2=10, val3=12):
    """State 0,1"""
    call = t988006000_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t988006000_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t988006000_x8(flag9=3503, val2=10, val3=12):
    """State 0,8"""
    assert t988006000_x35()
    """State 1"""
    if GetEventFlag(flag9):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t988006000_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t988006000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t988006000_x9(actionbutton1=6000, flag12=6000, flag13=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t988006000_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t988006000_x0(actionbutton1=actionbutton1, flag13=flag13, flag17=6000, flag18=6000, flag19=6000,
                flag20=6000, flag12=flag12))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t988006000_x10(machine1=_, val6=_):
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

def t988006000_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t988006000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t988006000_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t988006000_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t988006000_x12():
    """State 0,1"""
    assert t988006000_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t988006000_x13(val1=5, z1=1):
    """State 0,2"""
    assert t988006000_x23()
    """State 1"""
    call = t988006000_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t988006000_x25()
    """State 4"""
    return 0

def t988006000_x14():
    """State 0,1"""
    assert t988006000_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t988006000_x15(val5=12):
    """State 0,1"""
    call = t988006000_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t988006000_x26()
    """State 3"""
    return 0

def t988006000_x16():
    """State 0,1"""
    assert t988006000_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t988006000_x17(val2=10, val3=12):
    """State 0,5"""
    assert t988006000_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t988006000_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t988006000_x28()
    """Unused"""
    """State 6"""
    return 0

def t988006000_x18():
    """State 0,2"""
    call = t988006000_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t988006000_x19():
    """State 0,1"""
    assert t988006000_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t988006000_x20():
    """State 0,1"""
    assert t988006000_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t988006000_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t988006000_x22(flag9=3503, flag10=3501, flag11=3502, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode2=1, mode3=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t988006000_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag12=flag12, flag13=flag13, flag14=flag14, flag15=flag15, flag16=flag16, z1=z1,
                             z2=z2, z3=z3, z4=z4, mode2=mode2, mode3=mode3)
        if CheckSelfDeath() or GetEventFlag(flag9):
            """State 3"""
            Label('L0')
            call = t988006000_x8(flag9=flag9, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag9):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag10) or GetEventFlag(flag11):
            """State 2"""
            call = t988006000_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag9):
                Goto('L0')
            elif not GetEventFlag(flag10) and not GetEventFlag(flag11):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t988006000_x34() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t988006000_x23():
    """State 0,1"""
    assert t988006000_x24()
    """State 2"""
    return 0

def t988006000_x24():
    """State 0,1"""
    assert t988006000_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t988006000_x25():
    """State 0,1"""
    call = t988006000_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t988006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t988006000_x26():
    """State 0,1"""
    call = t988006000_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t988006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t988006000_x27():
    """State 0,1"""
    call = t988006000_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t988006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t988006000_x28():
    """State 0,1"""
    call = t988006000_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t988006000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t988006000_x29(text1=_, flag1=_, mode6=1):
    """State 0,5"""
    assert t988006000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag1, FlagState.On)
    """State 6"""
    return 0

def t988006000_x30(text3=_, flag4=_, mode5=1):
    """State 0,5"""
    assert t988006000_x32() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag4, FlagState.On)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 1)
    """State 4"""
    if mode5 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t988006000_x31(text8=_, mode4=1):
    """State 0,4"""
    assert t988006000_x32() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text8, -1, -1, 1)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t988006000_x32():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t988006000_x33():
    """State 0,1"""
    assert t988006000_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t988006000_x34():
    """State 0,1"""
    assert t988006000_x1()
    """State 2"""
    return 0

def t988006000_x35():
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

def t988006000_x36(flag7=_, flag8=_, text6=_, text7=_):
    """State 0,1"""
    if not GetEventFlag(flag7):
        """State 2,4"""
        assert t988006000_x29(text1=text6, flag1=flag7, mode6=1)
    else:
        """State 3,5"""
        assert t988006000_x29(text1=text7, flag1=flag8, mode6=1)
    """State 6"""
    return 0

def t988006000_x37(flag5=1044372711, flag6=1044372712, text4=_, text5=_):
    """State 0,1"""
    if not GetEventFlag(flag5):
        """State 2,5"""
        assert t988006000_x30(text3=text4, flag4=flag5, mode5=1)
    elif not GetEventFlag(flag6):
        """State 3,6"""
        assert t988006000_x30(text3=text5, flag4=flag6, mode5=1)
    else:
        """State 4"""
        pass
    """State 7"""
    return 0

def t988006000_x38(flag4=_, text3=_):
    """State 0,1"""
    if not GetEventFlag(flag4):
        """State 4"""
        assert t988006000_x30(text3=text3, flag4=flag4, mode5=1)
    else:
        """State 3"""
        pass
    """State 2"""
    Quit()
    """Unused"""
    """State 5"""
    return 0

def t988006000_x39(flag1=_, flag2=_, text1=_, text2=_, mode1=1, flag3=_):
    """State 0,1"""
    if not GetEventFlag(flag1):
        """State 2,8"""
        assert t988006000_x29(text1=text1, flag1=flag1, mode6=1)
        """State 3"""
        if mode1 == 1:
            """State 4,5"""
            SetEventFlag(flag3, FlagState.On)
        else:
            """State 7"""
            pass
    else:
        """State 6,9"""
        assert t988006000_x29(text1=text2, flag1=flag2, mode6=1)
    """State 10"""
    return 0

def t988006000_x40():
    """State 0,1"""
    if GetEventFlag(3505) and not GetEventFlag(1044379255):
        """State 2,4"""
        def WhilePaused():
            GiveSpEffectToSelf(9625)
        assert t988006000_x42()
    else:
        """State 3,5"""
        # actionbutton:6000:"Talk"
        assert (t988006000_x0(actionbutton1=6000, flag13=3500, flag17=6000, flag18=6000, flag19=6000, flag20=6000,
                flag12=6000))
    """State 6"""
    return 0

def t988006000_x41():
    """State 0,1"""
    if GetEventFlag(3505):
        """State 3,14"""
        assert t988006000_x39(flag1=1044379257, flag2=1044379262, text1=97300400, text2=97300500, mode1=1, flag3=1044379256)
    elif GetEventFlag(3506):
        """State 4,2"""
        if not GetEventFlag(1044382711):
            """State 5,12"""
            assert t988006000_x36(flag7=1044389253, flag8=1044389254, text6=97301000, text7=97301100)
        else:
            """State 6,8"""
            if not GetEventFlag(1044389255):
                """State 10,9"""
                SetEventFlag(1044389255, FlagState.On)
                assert GetCurrentStateElapsedFrames() > 1
            else:
                """State 11"""
                pass
            """State 15"""
            assert (t988006000_x39(flag1=1044389263, flag2=1044389257, text1=97301200, text2=97301300, mode1=1,
                    flag3=1044389256))
    else:
        """State 7,13"""
        assert t988006000_x36(flag7=1044379270, flag8=1044379271, text6=97302000, text7=97302100)
    """State 16"""
    return 0

def t988006000_x42():
    """State 0"""
    while True:
        """State 20"""
        # actionbutton:6000:"Talk"
        call = t988006000_x0(actionbutton1=6000, flag13=3500, flag17=6000, flag18=6000, flag19=6000, flag20=6000,
                             flag12=6000)
        if call.Done():
            break
        elif (GetDistanceToPlayer() < 10 and not GetEventFlag(1044372713) and not GetEventFlag(1044379255) and
              not GetEventFlag(1044372716) and not GetEventFlag(1044372714) and not GetEventFlag(1044382712)):
            """State 5"""
            pass
        elif (GetEventFlag(1044372715) and not GetEventFlag(1044372713) and not GetEventFlag(1044379255) and not
              GetEventFlag(1044372716) and not GetEventFlag(1044382712) and not GetEventFlag(1044372714)):
            """State 6"""
            pass
        elif (GetEventFlag(1044379258) and not GetEventFlag(1044372717) and not GetEventFlag(1044379255) and CheckSpecificPersonTalkHasEnded(0)
              and GetEventFlag(1044372716) and not GetEventFlag(1044382712)):
            """State 12,13"""
            SetEventFlag(1044372717, FlagState.On)
            SetEventFlag(1044372713, FlagState.On)
            """State 23"""
            call = t988006000_x31(text8=97300200, mode4=1)
            if call.Done() and CheckSpecificPersonTalkHasEnded(0):
                continue
            elif GetEventFlag(1044379255):
                """State 15,25"""
                assert t988006000_x1()
                continue
        elif (not GetEventFlag(1044379255) and GetEventFlag(1044372713) and CheckSpecificPersonTalkHasEnded(0)
              and not GetEventFlag(1044372714)):
            """State 17,19"""
            SetEventFlag(1044372714, FlagState.On)
            """State 18"""
            SetEventFlag(1044372713, FlagState.Off)
            continue
        elif (not GetEventFlag(1044379255) and GetEventFlag(1044372717) and CheckSpecificPersonTalkHasEnded(0)
              and not GetEventFlag(1044382712)):
            """State 9,11"""
            SetEventFlag(1044372714, FlagState.On)
            SetEventFlag(1044382712, FlagState.On)
            """State 10"""
            SetEventFlag(1044372713, FlagState.Off)
            SetEventFlag(1044372717, FlagState.Off)
            continue
        elif GetEventFlag(1044379255) and not GetEventFlag(1044379260):
            """State 1,2"""
            SetEventFlag(1044379260, FlagState.On)
            """State 3"""
            if GetDistanceToPlayer() < 30:
                """State 16,21"""
                assert t988006000_x31(text8=97300300, mode4=1)
                continue
            else:
                """State 4"""
                continue
        """State 7"""
        SetEventFlag(1044372713, FlagState.On)
        """State 8"""
        SetEventFlag(1044379258, FlagState.On)
        """State 22"""
        call = t988006000_x31(text8=97300100, mode4=1)
        if call.Done() and CheckSpecificPersonTalkHasEnded(0):
            pass
        elif GetEventFlag(1044379255) or GetEventFlag(1044372716):
            """State 14,24"""
            assert t988006000_x1()
    """State 26"""
    return 0

def t988006000_x43():
    """State 0,1"""
    if GetEventFlag(3505):
        """State 2,5"""
        assert t988006000_x37(flag5=1044372711, flag6=1044372712, text4=97380000, text5=97380100)
    elif GetEventFlag(3506) and not GetEventFlag(1044389256):
        """State 4,6"""
        assert t988006000_x37(flag5=1044372711, flag6=1044372712, text4=97381000, text5=97381100)
    else:
        """State 3,7"""
        assert t988006000_x37(flag5=1044372711, flag6=1044372712, text4=97382000, text5=97382100)
    """State 8"""
    return 0

def t988006000_x44():
    """State 0,1"""
    if GetEventFlag(3505):
        """State 2,5"""
        t988006000_x38(flag4=1044379252, text3=97380200)
        Quit()
    elif GetEventFlag(3506) and not GetEventFlag(1044389256):
        """State 3,6"""
        t988006000_x38(flag4=1044389252, text3=97381200)
        Quit()
    else:
        """State 4,7"""
        t988006000_x38(flag4=1044389252, text3=97382200)
        Quit()
    """Unused"""
    """State 8"""
    return 0

def t988006000_x45():
    """State 0,1"""
    if GetEventFlag(3505):
        """State 2,5"""
        assert t988006000_x31(text8=97380300, mode4=1)
    elif GetEventFlag(3506) and not GetEventFlag(1044389256):
        """State 3,6"""
        assert t988006000_x31(text8=97381300, mode4=1)
    else:
        """State 4,7"""
        assert t988006000_x31(text8=97382300, mode4=1)
    """State 8"""
    return 0

def t988006000_x46():
    """State 0,1"""
    if GetEventFlag(3505):
        """State 2,5"""
        assert t988006000_x31(text8=97380400, mode4=1)
    elif GetEventFlag(3506) and not GetEventFlag(1044389256):
        """State 3,6"""
        assert t988006000_x31(text8=97381400, mode4=1)
    else:
        """State 4,7"""
        assert t988006000_x31(text8=97382400, mode4=1)
    """State 8"""
    return 0

