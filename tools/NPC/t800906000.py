# -*- coding: utf-8 -*-
def t800906000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t800906000_x6(flag17=4963, flag18=4961, flag19=4962, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag20=6000, flag21=6001, flag22=6000, flag23=6000, flag24=6000, z6=1, z7=1000000, z8=1000000,
                  z9=1000000, mode3=1, mode4=1)
    Quit()

def t800906000_1000():
    """State 0,2,3"""
    assert t800906000_x37(flag7=4960, flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099)
    """State 1"""
    EndMachine(1000)
    Quit()

def t800906000_1001():
    """State 0,2,3"""
    assert t800906000_x38(flag16=1043372700, z5=1043379200)
    """State 1"""
    EndMachine(1001)
    Quit()

def t800906000_1100():
    """State 0,2,3"""
    assert t800906000_x39(flag10=1043372700, flag11=1043379200)
    """State 1"""
    EndMachine(1100)
    Quit()

def t800906000_1101():
    """State 0,2,3"""
    assert t800906000_x40(flag13=1043372700, z4=1043379200)
    """State 1"""
    EndMachine(1101)
    Quit()

def t800906000_1102():
    """State 0,2,3"""
    t800906000_x41(flag4=4700, flag5=1043372700, flag6=1043379200)
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t800906000_1103():
    """State 0,2,3"""
    assert t800906000_x42()
    """State 1"""
    EndMachine(1103)
    Quit()

def t800906000_2000():
    """State 0,2,3"""
    assert t800906000_x43(z1=4700, flag3=1043372700, z2=1043379200)
    """State 1"""
    EndMachine(2000)
    Quit()

def t800906000_80002():
    """State 0,2"""
    assert t800906000_x98()
    """State 1"""
    EndMachine(80002)
    Quit()

def t800906000_80200():
    """State 0,2"""
    assert t800906000_x97(flag1=1043372700, flag2=1043379200)
    """State 1"""
    EndMachine(80200)
    Quit()

def t800906000_x0(actionbutton1=6000, flag21=6001, flag26=6000, flag27=6000, flag28=6000, flag29=6000, flag20=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag21) or GetEventFlag(flag26) or GetEventFlag(flag27) or GetEventFlag(flag28) or
                GetEventFlag(flag29))
        """State 4"""
        assert not GetEventFlag(flag20)
        """State 2"""
        if (GetEventFlag(flag20) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag21) and not GetEventFlag(flag26) and not GetEventFlag(flag27)
            and not GetEventFlag(flag28) and not GetEventFlag(flag29))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t800906000_x1():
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

def t800906000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t800906000_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t800906000_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t800906000_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t800906000_x1()
    else:
        """State 4,7"""
        call = t800906000_x34()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t800906000_x1()
    """State 9"""
    return 0

def t800906000_x5():
    """State 0,1"""
    assert t800906000_x1()
    """State 2"""
    return 0

def t800906000_x6(flag17=4963, flag18=4961, flag19=4962, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag20=6000, flag21=6001, flag22=6000, flag23=6000, flag24=6000, z6=1, z7=1000000, z8=1000000,
                  z9=1000000, mode3=1, mode4=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t800906000_x23(flag17=flag17, flag18=flag18, flag19=flag19, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag20=flag20, flag21=flag21, flag22=flag22,
                              flag23=flag23, flag24=flag24, z6=z6, z7=z7, z8=z8, z9=z9, mode3=mode3, mode4=mode4)
        assert IsClientPlayer()
        """State 1"""
        call = t800906000_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t800906000_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag20=6000, flag21=6001, flag22=6000,
                  flag23=6000, flag24=6000, z6=1, z7=1000000, z8=1000000, z9=1000000, mode3=1, mode4=1):
    """State 0"""
    while True:
        """State 2"""
        call = t800906000_x10(actionbutton1=actionbutton1, flag20=flag20, flag21=flag21, z7=z7, z8=z8, z9=z9)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t800906000_x14(val1=val1, z6=z6)
            def WhilePaused():
                ChangeCameraIf(GetDistanceToPlayer() > 2.5, -1)
                RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
                GiveSpEffectToPlayer(9640)
                SetLookAtEntityForTalkIf(mode3 == 1, -1, 0)
                SetLookAtEntityForTalkIf(mode4 == 1, 0, -1)
            def ExitPause():
                ChangeCamera(-1)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif IsAttackedBySomeone() and not DoesSelfHaveSpEffect(9626) and not DoesSelfHaveSpEffect(9627):
            pass
        elif GetEventFlag(flag24):
            Goto('L0')
        elif GetEventFlag(flag22) and not GetEventFlag(flag23) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t800906000_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t800906000_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t800906000_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t800906000_x8(val2=10, val3=12):
    """State 0,1"""
    call = t800906000_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t800906000_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t800906000_x9(flag17=4963, val2=10, val3=12):
    """State 0,8"""
    assert t800906000_x36()
    """State 1"""
    if GetEventFlag(flag17):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t800906000_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t800906000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t800906000_x10(actionbutton1=6000, flag20=6000, flag21=6001, z7=1000000, z8=1000000, z9=1000000):
    """State 0,1"""
    call = t800906000_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t800906000_x0(actionbutton1=actionbutton1, flag21=flag21, flag26=6000, flag27=6000, flag28=6000,
                flag29=6000, flag20=flag20))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800906000_x11(machine1=_, val6=_):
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

def t800906000_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t800906000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t800906000_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t800906000_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t800906000_x13():
    """State 0,1"""
    assert t800906000_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t800906000_x14(val1=5, z6=1):
    """State 0,2"""
    assert t800906000_x24()
    """State 1"""
    call = t800906000_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t800906000_x26()
    """State 4"""
    return 0

def t800906000_x15():
    """State 0,1"""
    assert t800906000_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t800906000_x16(val5=12):
    """State 0,1"""
    call = t800906000_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t800906000_x27()
    """State 3"""
    return 0

def t800906000_x17():
    """State 0,1"""
    assert t800906000_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t800906000_x18(val2=10, val3=12):
    """State 0,5"""
    assert t800906000_x36()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t800906000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t800906000_x29()
    """Unused"""
    """State 6"""
    return 0

def t800906000_x19():
    """State 0,2"""
    call = t800906000_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t800906000_x20():
    """State 0,1"""
    assert t800906000_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t800906000_x21():
    """State 0,1"""
    assert t800906000_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t800906000_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t800906000_x23(flag17=4963, flag18=4961, flag19=4962, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag20=6000, flag21=6001, flag22=6000, flag23=6000, flag24=6000, z6=1, z7=1000000, z8=1000000,
                   z9=1000000, mode3=1, mode4=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t800906000_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag20=flag20, flag21=flag21, flag22=flag22, flag23=flag23, flag24=flag24, z6=z6,
                             z7=z7, z8=z8, z9=z9, mode3=mode3, mode4=mode4)
        if CheckSelfDeath() or GetEventFlag(flag17):
            """State 3"""
            Label('L0')
            call = t800906000_x9(flag17=flag17, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag17):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag18) or GetEventFlag(flag19):
            """State 2"""
            call = t800906000_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag17):
                Goto('L0')
            elif not GetEventFlag(flag18) and not GetEventFlag(flag19):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t800906000_x35() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t800906000_x24():
    """State 0,1"""
    assert t800906000_x25()
    """State 2"""
    return 0

def t800906000_x25():
    """State 0,1"""
    assert t800906000_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t800906000_x26():
    """State 0,1"""
    call = t800906000_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t800906000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800906000_x27():
    """State 0,1"""
    call = t800906000_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t800906000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800906000_x28():
    """State 0,1"""
    call = t800906000_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t800906000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800906000_x29():
    """State 0,1"""
    call = t800906000_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t800906000_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800906000_x30(text5=_, flag25=_, mode7=1):
    """State 0,5"""
    assert t800906000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text5, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode7 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag25, FlagState.On)
    """State 6"""
    return 0

def t800906000_x31(text1=_, mode6=1):
    """State 0,4"""
    assert t800906000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode6 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t800906000_x32(text4=_, mode5=1):
    """State 0,4"""
    assert t800906000_x33() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text4, -1, -1, 1)
    """State 3"""
    if mode5 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t800906000_x33():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t800906000_x34():
    """State 0,1"""
    assert t800906000_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t800906000_x35():
    """State 0,1"""
    assert t800906000_x1()
    """State 2"""
    return 0

def t800906000_x36():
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

def t800906000_x37(flag7=4960, flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0,1"""
    def WhilePaused():
        GiveSpEffectToSelf(9610)
    assert t800906000_x93(flag7=flag7, flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    """State 2"""
    return 0

def t800906000_x38(flag16=1043372700, z5=1043379200):
    """State 0"""
    if GetEventFlag(6 + flag16):
        """State 1,3"""
        assert t800906000_x32(text4=95090800, mode5=1)
    else:
        """State 2,4"""
        assert t800906000_x32(text4=95090900, mode5=1)
    """State 5"""
    return 0

def t800906000_x39(flag10=1043372700, flag11=1043379200):
    """State 0,1"""
    assert t800906000_x92(flag10=flag10, flag11=flag11)
    """State 2"""
    return 0

def t800906000_x40(flag13=1043372700, z4=1043379200):
    """State 0"""
    if not GetEventFlag(7 + flag13):
        """State 1,3"""
        assert t800906000_x51(text2=95090000, flag14=7, flag3=flag13, mode1=1)
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t800906000_x41(flag4=4700, flag5=1043372700, flag6=1043379200):
    """State 0"""
    if not DoesSelfHaveSpEffect(9602):
        """State 1"""
        t800906000_x94(flag4=flag4, flag5=flag5, flag6=flag6)
        def WhilePaused():
            GiveSpEffectToSelf(9612)
        Quit()
    else:
        """State 2"""
        t800906000_x95(flag4=flag4, flag5=flag5, flag6=flag6)
        def ExitPause():
            GiveSpEffectToSelf(9612)
        Quit()
    """Unused"""
    """State 3"""
    return 0

def t800906000_x42():
    """State 0,1,3"""
    assert t800906000_x32(text4=95091100, mode5=1)
    """State 5"""
    Label('L0')
    return 0
    """Unused"""
    """State 2,4"""
    assert t800906000_x32(text4=95091000, mode5=1)
    Goto('L0')

def t800906000_x43(z1=4700, flag3=1043372700, z2=1043379200):
    """State 0,1"""
    assert t800906000_x96(z1=z1, flag3=flag3, z2=z2)
    """State 2"""
    return 0

def t800906000_x44(flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0"""
    if GetEventFlag(4980):
        """State 1"""
        assert t800906000_x45(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4982):
        """State 2"""
        assert t800906000_x47(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4983):
        """State 3"""
        assert t800906000_x48(flag8=flag8, flag9=flag9)
    """State 5"""
    Label('L0')
    return 0
    """Unused"""
    """State 4"""
    assert t800906000_x56(flag8=flag8, flag9=flag9)
    Goto('L0')

def t800906000_x45(flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0,1"""
    assert t800906000_x49(flag8=flag8, flag9=flag9)
    """State 2"""
    assert t800906000_x52(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    """State 3"""
    assert t800906000_x90()
    """State 4"""
    return 0

def t800906000_x46(flag8=1043372700, flag9=1043379200, text1=_):
    """State 0,3"""
    assert t800906000_x31(text1=text1, mode6=1)
    """State 1"""
    SetEventFlag(48 + flag9, FlagState.On)
    """State 2"""
    SetEventFlag(6 + flag8, FlagState.On)
    """State 4"""
    assert t800906000_x51(text2=95090505, flag14=5, flag3=flag8, mode1=1)
    """State 5"""
    return 0

def t800906000_x47(flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0,1"""
    assert t800906000_x57(flag8=flag8, flag9=flag9)
    """State 2"""
    assert t800906000_x52(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    """State 3"""
    assert t800906000_x59()
    """State 4"""
    return 0

def t800906000_x48(flag8=1043372700, flag9=1043379200):
    """State 0,1"""
    assert t800906000_x60(flag8=flag8, flag9=flag9)
    """State 2"""
    return 0

def t800906000_x49(flag8=1043372700, flag9=1043379200):
    """State 0,3"""
    call = t800906000_x11(machine1=80000, val6=80000)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x54(flag8=flag8, flag9=flag9)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x50(text3=_, flag15=_, flag2=_, mode2=1):
    """State 0,5"""
    assert t800906000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode2 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag15 + flag2, FlagState.On)
    """State 6"""
    return 0

def t800906000_x51(text2=_, flag14=_, flag3=_, mode1=1):
    """State 0,5"""
    assert t800906000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag14 + flag3, FlagState.On)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 1)
    """State 4"""
    if mode1 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t800906000_x52(flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0,3"""
    ClearPreviousMenuSelection()
    ClearTalkActionState()
    SetWorkValue(0, GetEventFlagValue(1300, 8))
    while True:
        """State 1"""
        ClearTalkListData()
        """State 2"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000011:"Sell"
        AddTalkListData(2, 20000011, -1)
        # action:20000000:"Talk"
        AddTalkListData(3, 20000000, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6"""
            OpenRegularShop(shop1, shop2)
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 7"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 3:
            """State 8"""
            assert t800906000_x53(flag8=flag8, flag9=flag9) and CheckSpecificPersonTalkHasEnded(0)
        else:
            """State 9"""
            return 0

def t800906000_x53(flag8=1043372700, flag9=1043379200):
    """State 0"""
    if GetEventFlag(4980):
        """State 1,4"""
        assert t800906000_x86(flag8=flag8, flag9=flag9)
    else:
        """State 2,3"""
        assert t800906000_x31(text1=95006500, mode6=1)
    """State 5"""
    return 0

def t800906000_x54(flag8=1043372700, flag9=1043379200):
    """State 0"""
    if not GetEventFlag(0 + flag8):
        """State 2"""
        if not GetEventFlag(4985):
            """State 3,6"""
            assert t800906000_x50(text3=95000100, flag15=1, flag2=flag9, mode2=1)
        else:
            """State 4,7"""
            assert t800906000_x50(text3=95000200, flag15=1, flag2=flag9, mode2=1)
        """State 5"""
        SetEventFlag(0 + flag8, FlagState.On)
    else:
        """State 1,8"""
        assert t800906000_x31(text1=95000300, mode6=1)
    """State 9"""
    return 0

def t800906000_x55():
    """State 0"""
    if not GetWorkValue(0) == GetEventFlagValue(1300, 8):
        """State 1,4"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x31(text1=95008200, mode6=1)
    elif DidYouDoSomethingInTheMenu(0):
        """State 2,5"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x31(text1=95000500, mode6=1)
    else:
        """State 3,6"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x31(text1=95002400, mode6=1)
    """State 7"""
    return 0

def t800906000_x56(flag8=1043372700, flag9=1043379200):
    """State 0,1"""
    SetEventFlag(5 + flag8, FlagState.On)
    def ExitPause():
        SetEventFlag(6 + flag8, FlagState.On)
    assert t800906000_x46(flag8=flag8, flag9=flag9, text1=95090500)
    """State 2"""
    return 0

def t800906000_x57(flag8=1043372700, flag9=1043379200):
    """State 0,3"""
    call = t800906000_x11(machine1=81000, val6=81000)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x58(flag8=flag8, flag9=flag9)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x58(flag8=1043372700, flag9=1043379200):
    """State 0"""
    if not GetEventFlag(4 + flag9):
        """State 2,4"""
        assert t800906000_x50(text3=95010000, flag15=1, flag2=flag9, mode2=1)
        """State 3"""
        SetEventFlag(4 + flag9, FlagState.On)
    else:
        """State 1,5"""
        assert t800906000_x31(text1=95010300, mode6=1)
    """State 6"""
    return 0

def t800906000_x59():
    """State 0,1"""
    def ExitPause():
        RequestAnimation(20012, -1)
    assert t800906000_x31(text1=95010600, mode6=1)
    """State 2"""
    return 0

def t800906000_x60(flag8=1043372700, flag9=1043379200):
    """State 0,3"""
    call = t800906000_x11(machine1=82000, val6=82000)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x61(flag8=flag8, flag9=flag9)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x61(flag8=1043372700, flag9=1043379200):
    """State 0"""
    if not GetEventFlag(5 + flag9):
        """State 2,4"""
        assert t800906000_x50(text3=95010700, flag15=1, flag2=flag9, mode2=1)
        """State 3"""
        SetEventFlag(5 + flag9, FlagState.On)
    else:
        """State 1,5"""
        assert t800906000_x31(text1=95011000, mode6=1)
    """State 6"""
    return 0

def t800906000_x62(flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0"""
    if GetEventFlag(4980):
        """State 1"""
        assert t800906000_x63(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4982):
        """State 3"""
        assert t800906000_x68(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4983):
        """State 4"""
        assert t800906000_x71(flag8=flag8, flag9=flag9)
    """State 5"""
    Label('L0')
    return 0
    """Unused"""
    """State 2"""
    assert t800906000_x67(flag8=flag8, flag9=flag9)
    Goto('L0')

def t800906000_x63(flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0,2"""
    assert t800906000_x64(flag8=flag8, flag9=flag9)
    """State 1"""
    assert t800906000_x52(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    """State 3"""
    assert t800906000_x91()
    """State 4"""
    return 0

def t800906000_x64(flag8=1043372700, flag9=1043379200):
    """State 0,3"""
    call = t800906000_x11(machine1=80100, val6=80100)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x65(flag8=flag8, flag9=flag9)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x65(flag8=1043372700, flag9=1043379200):
    """State 0"""
    if not GetEventFlag(0 + flag8):
        """State 2,4"""
        assert t800906000_x50(text3=95002000, flag15=2, flag2=flag9, mode2=1)
        """State 3"""
        SetEventFlag(0 + flag8, FlagState.On)
    else:
        """State 1,5"""
        assert t800906000_x31(text1=95002200, mode6=1)
    """State 6"""
    return 0

def t800906000_x66():
    """State 0"""
    if not GetWorkValue(0) == GetEventFlagValue(1300, 8):
        """State 1,4"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x31(text1=95008200, mode6=1)
    elif DidYouDoSomethingInTheMenu(0):
        """State 2,5"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x31(text1=95002500, mode6=1)
    else:
        """State 3,6"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x31(text1=95002400, mode6=1)
    """State 7"""
    return 0

def t800906000_x67(flag8=1043372700, flag9=1043379200):
    """State 0,1"""
    SetEventFlag(5 + flag8, FlagState.On)
    def ExitPause():
        SetEventFlag(6 + flag8, FlagState.On)
    assert t800906000_x46(flag8=flag8, flag9=flag9, text1=95090500)
    """State 2"""
    return 0

def t800906000_x68(flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0,3"""
    assert t800906000_x69(flag8=flag8, flag9=flag9)
    """State 1"""
    assert t800906000_x52(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    """State 2"""
    assert t800906000_x59()
    """State 4"""
    return 0

def t800906000_x69(flag8=1043372700, flag9=1043379200):
    """State 0,3"""
    call = t800906000_x11(machine1=81100, val6=81100)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x70(flag8=flag8, flag9=flag9)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x70(flag8=1043372700, flag9=1043379200):
    """State 0"""
    if not GetEventFlag(4 + flag9):
        """State 2,4"""
        assert t800906000_x50(text3=95010100, flag15=2, flag2=flag9, mode2=1)
        """State 3"""
        SetEventFlag(4 + flag9, FlagState.On)
    else:
        """State 1,5"""
        assert t800906000_x31(text1=95010400, mode6=1)
    """State 6"""
    return 0

def t800906000_x71(flag8=1043372700, flag9=1043379200):
    """State 0,1"""
    assert t800906000_x72(flag8=flag8, flag9=flag9)
    """State 2"""
    return 0

def t800906000_x72(flag8=1043372700, flag9=1043379200):
    """State 0,3"""
    call = t800906000_x11(machine1=82100, val6=82100)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x73(flag8=flag8, flag9=flag9)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x73(flag8=1043372700, flag9=1043379200):
    """State 0"""
    if not GetEventFlag(5 + flag9):
        """State 2,4"""
        assert t800906000_x50(text3=95010800, flag15=2, flag2=flag9, mode2=1)
        """State 3"""
        SetEventFlag(5 + flag9, FlagState.On)
    else:
        """State 1,5"""
        assert t800906000_x31(text1=95011000, mode6=1)
    """State 6"""
    return 0

def t800906000_x74(flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0"""
    if GetEventFlag(4980):
        """State 1"""
        assert t800906000_x75(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4982):
        """State 3"""
        assert t800906000_x80(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    elif GetEventFlag(4983):
        """State 4"""
        assert t800906000_x83(flag8=flag8, flag9=flag9)
    """State 5"""
    Label('L0')
    return 0
    """Unused"""
    """State 2"""
    assert t800906000_x79(flag8=flag8, flag9=flag9)
    Goto('L0')

def t800906000_x75(flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0,2"""
    assert t800906000_x76(flag8=flag8, flag9=flag9)
    """State 1"""
    assert t800906000_x52(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    """State 3"""
    assert t800906000_x89()
    """State 4"""
    return 0

def t800906000_x76(flag8=1043372700, flag9=1043379200):
    """State 0,3"""
    call = t800906000_x11(machine1=80200, val6=80200)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x77(flag8=flag8, flag9=flag9)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x77(flag8=1043372700, flag9=1043379200):
    """State 0"""
    if not GetEventFlag(0 + flag8):
        """State 2,4"""
        assert t800906000_x50(text3=95004000, flag15=3, flag2=flag9, mode2=1)
        """State 3"""
        SetEventFlag(0 + flag8, FlagState.On)
    else:
        """State 1,5"""
        assert t800906000_x31(text1=95004200, mode6=1)
    """State 6"""
    return 0

def t800906000_x78():
    """State 0"""
    if not GetWorkValue(0) == GetEventFlagValue(1300, 8):
        """State 1,3"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x31(text1=95008200, mode6=1)
    else:
        """State 2,4"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x31(text1=95004400, mode6=1)
    """State 5"""
    return 0

def t800906000_x79(flag8=1043372700, flag9=1043379200):
    """State 0,1"""
    SetEventFlag(5 + flag8, FlagState.On)
    def ExitPause():
        SetEventFlag(6 + flag8, FlagState.On)
    assert t800906000_x46(flag8=flag8, flag9=flag9, text1=95090590)
    """State 2"""
    return 0

def t800906000_x80(flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0,3"""
    assert t800906000_x81(z3=0, flag12=0)
    """State 1"""
    assert t800906000_x52(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    """State 2"""
    assert t800906000_x59()
    """State 4"""
    return 0

def t800906000_x81(z3=0, flag12=0):
    """State 0,3"""
    call = t800906000_x11(machine1=81200, val6=81200)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x82(z3=z3, flag12=flag12)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x82(z3=0, flag12=0):
    """State 0"""
    if not GetEventFlag(4 + flag12):
        """State 2,4"""
        assert t800906000_x50(text3=95010200, flag15=3, flag2=flag12, mode2=1)
        """State 3"""
        SetEventFlag(4 + flag12, FlagState.On)
    else:
        """State 1,5"""
        assert t800906000_x31(text1=95010500, mode6=1)
    """State 6"""
    return 0

def t800906000_x83(flag8=1043372700, flag9=1043379200):
    """State 0,1"""
    assert t800906000_x84(flag8=flag8, flag9=flag9)
    """State 2"""
    return 0

def t800906000_x84(flag8=1043372700, flag9=1043379200):
    """State 0,3"""
    call = t800906000_x11(machine1=82200, val6=82200)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x85(flag8=flag8, flag9=flag9)
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x85(flag8=1043372700, flag9=1043379200):
    """State 0"""
    if not GetEventFlag(5 + flag9):
        """State 2,4"""
        assert t800906000_x50(text3=95010900, flag15=3, flag2=flag9, mode2=1)
        """State 3"""
        SetEventFlag(5 + flag9, FlagState.On)
    else:
        """State 1,5"""
        assert t800906000_x31(text1=95011000, mode6=1)
    """State 6"""
    return 0

def t800906000_x86(flag8=1043372700, flag9=1043379200):
    """State 0,1"""
    assert t800906000_x11(machine1=80002, val6=80002)
    """State 2"""
    return 0

def t800906000_x87(flag5=1043372700, flag6=1043379200):
    """State 0"""
    if not GetEventFlag(5 + flag5):
        """State 2"""
        if not GetEventFlag(48 + flag6):
            """State 4,6"""
            SetEventFlag(5 + flag5, FlagState.On)
            """State 8"""
            assert t800906000_x51(text2=95090100, flag14=48, flag3=flag6, mode1=1)
        else:
            """State 5,7"""
            SetEventFlag(5 + flag5, FlagState.On)
            """State 9"""
            assert t800906000_x32(text4=95090300, mode5=1)
    else:
        """State 3"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 10"""
    return 0

def t800906000_x88(flag5=1043372700, flag6=1043379200):
    """State 0"""
    if not GetEventFlag(5 + flag5):
        """State 2"""
        if not GetEventFlag(48 + flag6):
            """State 4,8"""
            assert t800906000_x51(text2=95090190, flag14=48, flag3=flag6, mode1=1)
        else:
            """State 5,7"""
            SetEventFlag(5 + flag5, FlagState.On)
            """State 9"""
            assert t800906000_x32(text4=95090390, mode5=1)
    else:
        """State 3"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 6"""
    SetEventFlag(5 + flag5, FlagState.On)
    Quit()
    """State 10"""
    return 0

def t800906000_x89():
    """State 0,3"""
    call = t800906000_x11(machine1=80201, val6=80201)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x78()
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x90():
    """State 0,3"""
    call = t800906000_x11(machine1=80001, val6=80001)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x55()
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x91():
    """State 0,3"""
    call = t800906000_x11(machine1=80101, val6=80101)
    if call.Get() == 1:
        """State 2,4"""
        assert t800906000_x66()
    elif call.Done():
        """State 1"""
        pass
    """State 5"""
    return 0

def t800906000_x92(flag10=1043372700, flag11=1043379200):
    """State 0,1,2"""
    SetEventFlag(8 + flag11, FlagState.On)
    """State 3"""
    assert t800906000_x51(text2=95090000, flag14=8, flag3=flag10, mode1=1)
    """State 4"""
    return 0

def t800906000_x93(flag7=4960, flag8=1043372700, flag9=1043379200, shop1=129050, shop2=129099):
    """State 0"""
    if GetEventFlag(5 + flag7):
        """State 1"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x44(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    elif GetEventFlag(6 + flag7):
        """State 2"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x62(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    elif GetEventFlag(7 + flag7):
        """State 3"""
        def ExitPause():
            RequestAnimation(20012, -1)
        assert t800906000_x74(flag8=flag8, flag9=flag9, shop1=shop1, shop2=shop2)
    """State 4"""
    return 0

def t800906000_x94(flag4=4700, flag5=1043372700, flag6=1043379200):
    """State 0"""
    if GetEventFlag(5 + flag4) or GetEventFlag(6 + flag4):
        """State 1"""
        t800906000_x87(flag5=flag5, flag6=flag6)
        Quit()
    elif GetEventFlag(7 + flag4):
        """State 2"""
        t800906000_x88(flag5=flag5, flag6=flag6)
        Quit()
    """Unused"""
    """State 3"""
    return 0

def t800906000_x95(flag4=4700, flag5=1043372700, flag6=1043379200):
    """State 0,6"""
    # actionbutton:6000:"Talk"
    call = t800906000_x0(actionbutton1=6000, flag21=6001, flag26=6000, flag27=6000, flag28=6000, flag29=6000, flag20=6000)
    if call.Done():
        """State 1"""
        pass
    elif IsPlayerAttacking():
        """State 5"""
        pass
    elif GetEventFlag(8 + flag5):
        """State 2"""
        pass
    """State 3,4"""
    if GetEventFlag(5 + flag4) or GetEventFlag(6 + flag4):
        """State 7"""
        t800906000_x87(flag5=flag5, flag6=flag6)
        def WhilePaused():
            GiveSpEffectToSelf(9612)
        Quit()
    elif GetEventFlag(7 + flag4):
        """State 8"""
        t800906000_x88(flag5=flag5, flag6=flag6)
        def WhilePaused():
            GiveSpEffectToSelf(9612)
        Quit()
    """Unused"""
    """State 9"""
    return 0

def t800906000_x96(z1=4700, flag3=1043372700, z2=1043379200):
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6000:"Talk"
        call = t800906000_x0(actionbutton1=6000, flag21=6001, flag26=6000, flag27=6000, flag28=6000, flag29=6000,
                             flag20=6000)
        if call.Done():
            break
        elif GetEventFlag(8 + flag3) and not GetEventFlag(9 + flag3):
            """State 1,3"""
            assert t800906000_x51(text2=95090000, flag14=9, flag3=flag3, mode1=1)
    """State 4"""
    return 0

def t800906000_x97(flag1=1043372700, flag2=1043379200):
    """State 0"""
    if not GetEventFlag(1043379220):
        """State 1,10"""
        assert t800906000_x31(text1=95008000, mode6=1)
        """State 7"""
        RequestAnimation(20015, -1)
        def WhilePaused():
            GiveSpEffectToSelf(9611)
        assert GetCurrentStateElapsedTime() > 2.5
        """State 8"""
        SetEventFlag(1043379220, FlagState.On)
        """State 4"""
        SetEventFlag(3 + flag2, FlagState.On)
        """State 2"""
        SetEventFlag(0 + flag1, FlagState.On)
        """State 9"""
        assert t800906000_x3(lot1=100400) and not IsMenuOpen(MenuType.Bonfire)
        """State 12"""
        assert t800906000_x31(text1=95008100, mode6=1)
    elif not GetEventFlag(0 + flag1):
        """State 3,11"""
        assert t800906000_x50(text3=95004000, flag15=3, flag2=flag2, mode2=1)
        """State 5"""
        SetEventFlag(0 + flag1, FlagState.On)
    else:
        """State 6,13"""
        assert t800906000_x31(text1=95004200, mode6=1)
    """State 14"""
    return 0

def t800906000_x98():
    """State 0"""
    if GetEventFlagValue(1300, 8) > 10 and not GetEventFlag(4986) and not GetEventFlag(1043379223):
        """State 1,4"""
        assert t800906000_x99()
    else:
        """State 2,3"""
        assert t800906000_x100()
    """State 5"""
    return 0

def t800906000_x99():
    """State 0,4"""
    assert t800906000_x31(text1=95008300, mode6=1)
    """State 1"""
    def WhilePaused():
        GiveSpEffectToSelf(9611)
    def ExitPause():
        RequestAnimation(20015, -1)
    assert GetCurrentStateElapsedTime() > 3.5
    """State 2"""
    SetEventFlag(1043379223, FlagState.On)
    """State 3"""
    # lot:100410:Perfume Bottle
    assert t800906000_x3(lot1=100410) and not IsMenuOpen(MenuType.Bonfire)
    """State 5"""
    assert t800906000_x31(text1=95008400, mode6=1)
    """State 6"""
    return 0

def t800906000_x100():
    """State 0"""
    if GetEventFlag(1043379221) and GetEventFlag(1043379222) and (GetEventFlag(1043379224) or not GetEventFlag(1043379220)):
        """State 2,3"""
        SetEventFlag(1043379221, FlagState.Off)
        SetEventFlag(1043379222, FlagState.Off)
        SetEventFlag(1043379224, FlagState.Off)
    else:
        """State 1"""
        pass
    """State 4"""
    if not GetEventFlag(1043379221):
        """State 5,8"""
        assert t800906000_x30(text5=95006000, flag25=1043379221, mode7=1)
    elif not GetEventFlag(1043379222):
        """State 6,9"""
        assert t800906000_x30(text5=95006100, flag25=1043379222, mode7=1)
    else:
        """State 7,10"""
        assert t800906000_x30(text5=95008101, flag25=1043379224, mode7=1)
    """State 11"""
    return 0

