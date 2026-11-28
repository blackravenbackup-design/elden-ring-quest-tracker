# -*- coding: utf-8 -*-
def t800106000_1():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6000:"Talk"
        call = t800106000_x5(flag37=4743, flag38=4741, flag39=4742, val2=5, val3=10, val4=12, val5=10, val6=12,
                             actionbutton1=6000, flag40=6000, flag41=6001, flag42=6000, flag43=6000, flag44=6000,
                             z3=1, z4=1000000, z5=1000000, z6=1000000, mode1=1, mode2=1)
        assert not GetEventFlag(4745)
        """State 1"""
        assert GetEventFlag(4745)

def t800106000_1000():
    """State 0,2,3"""
    assert (t800106000_x38(val1=802, flag1=1050309251, flag2=1050309252, flag3=1050309254, flag4=1050309255, flag5=1050309256,
            flag6=1050309290, shop1=600501, shop2=600550, flag7=1050309297, flag8=1050302710, flag9=1050309298,
            flag10=1050309294, flag11=1050309295, flag12=1050302715, flag13=1050302716, flag14=1050309260, flag15=1050309261,
            z1=1050309265, flag16=1050309266, flag17=1050302718, flag18=1050309270, flag19=1050309271, flag20=1050309272,
            flag21=1050309275, flag22=1050309276, flag23=1050309277, flag24=1050302719, flag25=1042399243, flag26=1050302717))
    """State 1"""
    EndMachine(1000)
    Quit()

def t800106000_1001():
    """State 0,2,3"""
    assert t800106000_x39()
    """State 1"""
    EndMachine(1001)
    Quit()

def t800106000_1101():
    """State 0,2,3"""
    assert t800106000_x40(flag35=1050309291, z2=4741, flag36=1050309297)
    """State 1"""
    EndMachine(1101)
    Quit()

def t800106000_1102():
    """State 0,2,3"""
    t800106000_x41(flag32=1050302710, flag33=1050309298, flag34=1050309297)
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t800106000_1103():
    """State 0,2,3"""
    assert t800106000_x42()
    """State 1"""
    EndMachine(1103)
    Quit()

def t800106000_x0(actionbutton1=6000, flag41=6001, flag45=6000, flag46=6000, flag47=6000, flag48=6000, flag40=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag41) or GetEventFlag(flag45) or GetEventFlag(flag46) or GetEventFlag(flag47) or
                GetEventFlag(flag48))
        """State 4"""
        assert not GetEventFlag(flag40)
        """State 2"""
        if (GetEventFlag(flag40) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag41) and not GetEventFlag(flag45) and not GetEventFlag(flag46)
            and not GetEventFlag(flag47) and not GetEventFlag(flag48))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t800106000_x1():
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

def t800106000_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t800106000_x3(val3=10, val4=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val3 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t800106000_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t800106000_x1()
    else:
        """State 4,7"""
        call = t800106000_x35()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t800106000_x1()
    """State 9"""
    return 0

def t800106000_x4():
    """State 0,1"""
    assert t800106000_x1()
    """State 2"""
    return 0

def t800106000_x5(flag37=4743, flag38=4741, flag39=4742, val2=5, val3=10, val4=12, val5=10, val6=12, actionbutton1=6000,
                  flag40=6000, flag41=6001, flag42=6000, flag43=6000, flag44=6000, z3=1, z4=1000000, z5=1000000,
                  z6=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t800106000_x22(flag37=flag37, flag38=flag38, flag39=flag39, val2=val2, val3=val3, val4=val4, val5=val5,
                              val6=val6, actionbutton1=actionbutton1, flag40=flag40, flag41=flag41, flag42=flag42,
                              flag43=flag43, flag44=flag44, z3=z3, z4=z4, z5=z5, z6=z6, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t800106000_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t800106000_x6(val2=5, val3=10, val4=12, val5=10, val6=12, actionbutton1=6000, flag40=6000, flag41=6001, flag42=6000,
                  flag43=6000, flag44=6000, z3=1, z4=1000000, z5=1000000, z6=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t800106000_x9(actionbutton1=actionbutton1, flag40=flag40, flag41=flag41, z4=z4, z5=z5, z6=z6)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t800106000_x13(val2=val2, z3=z3)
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
        elif GetEventFlag(flag44):
            Goto('L0')
        elif GetEventFlag(flag42) and not GetEventFlag(flag43) and GetDistanceToPlayer() < val5:
            """State 5"""
            call = t800106000_x15(val6=val6)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val6 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t800106000_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t800106000_x11(val3=val3, val4=val4)
    """Unused"""
    """State 7"""
    return 0

def t800106000_x7(val3=10, val4=12):
    """State 0,1"""
    call = t800106000_x17(val3=val3, val4=val4)
    assert IsPlayerDead()
    """State 2"""
    t800106000_x3(val3=val3, val4=val4)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t800106000_x8(flag37=4743, val3=10, val4=12):
    """State 0,8"""
    assert t800106000_x37()
    """State 1"""
    if GetEventFlag(flag37):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val3:
            """State 4,6"""
            call = t800106000_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t800106000_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t800106000_x9(actionbutton1=6000, flag40=6000, flag41=6001, z4=1000000, z5=1000000, z6=1000000):
    """State 0,1"""
    call = t800106000_x10(machine1=2000, val7=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t800106000_x0(actionbutton1=actionbutton1, flag41=flag41, flag45=6000, flag46=6000, flag47=6000,
                flag48=6000, flag40=flag40))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800106000_x10(machine1=_, val7=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val7
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t800106000_x11(val3=10, val4=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t800106000_x1()
    """State 3"""
    if GetDistanceToPlayer() < val3:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t800106000_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t800106000_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t800106000_x12():
    """State 0,1"""
    assert t800106000_x10(machine1=1101, val7=1101)
    """State 2"""
    return 0

def t800106000_x13(val2=5, z3=1):
    """State 0,2"""
    assert t800106000_x23()
    """State 1"""
    call = t800106000_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val2 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t800106000_x25()
    """State 4"""
    return 0

def t800106000_x14():
    """State 0,1"""
    assert t800106000_x10(machine1=1000, val7=1000)
    """State 2"""
    return 0

def t800106000_x15(val6=12):
    """State 0,1"""
    call = t800106000_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val6 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t800106000_x26()
    """State 3"""
    return 0

def t800106000_x16():
    """State 0,1"""
    assert t800106000_x10(machine1=1100, val7=1100)
    """State 2"""
    return 0

def t800106000_x17(val3=10, val4=12):
    """State 0,5"""
    assert t800106000_x37()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val3
        """State 3"""
        call = t800106000_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val4 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t800106000_x28()
    """Unused"""
    """State 6"""
    return 0

def t800106000_x18():
    """State 0,2"""
    call = t800106000_x10(machine1=1102, val7=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t800106000_x19():
    """State 0,1"""
    assert t800106000_x10(machine1=1001, val7=1001)
    """State 2"""
    return 0

def t800106000_x20():
    """State 0,1"""
    assert t800106000_x10(machine1=1103, val7=1103)
    """State 2"""
    return 0

def t800106000_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t800106000_x22(flag37=4743, flag38=4741, flag39=4742, val2=5, val3=10, val4=12, val5=10, val6=12, actionbutton1=6000,
                   flag40=6000, flag41=6001, flag42=6000, flag43=6000, flag44=6000, z3=1, z4=1000000, z5=1000000,
                   z6=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t800106000_x6(val2=val2, val3=val3, val4=val4, val5=val5, val6=val6, actionbutton1=actionbutton1,
                             flag40=flag40, flag41=flag41, flag42=flag42, flag43=flag43, flag44=flag44, z3=z3,
                             z4=z4, z5=z5, z6=z6, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag37):
            """State 3"""
            Label('L0')
            call = t800106000_x8(flag37=flag37, val3=val3, val4=val4)
            if not CheckSelfDeath() and not GetEventFlag(flag37):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag38) or GetEventFlag(flag39):
            """State 2"""
            call = t800106000_x7(val3=val3, val4=val4)
            if CheckSelfDeath() or GetEventFlag(flag37):
                Goto('L0')
            elif not GetEventFlag(flag38) and not GetEventFlag(flag39):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t800106000_x36() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t800106000_x23():
    """State 0,1"""
    assert t800106000_x24()
    """State 2"""
    return 0

def t800106000_x24():
    """State 0,1"""
    assert t800106000_x10(machine1=1104, val7=1104)
    """State 2"""
    return 0

def t800106000_x25():
    """State 0,1"""
    call = t800106000_x10(machine1=1201, val7=1201)
    if call.Get() == 1:
        """State 2"""
        assert t800106000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800106000_x26():
    """State 0,1"""
    call = t800106000_x10(machine1=1300, val7=1300)
    if call.Get() == 1:
        """State 2"""
        assert t800106000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800106000_x27():
    """State 0,1"""
    call = t800106000_x10(machine1=1301, val7=1301)
    if call.Get() == 1:
        """State 2"""
        assert t800106000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800106000_x28():
    """State 0,1"""
    call = t800106000_x10(machine1=1302, val7=1302)
    if call.Get() == 1:
        """State 2"""
        assert t800106000_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800106000_x29(text5=_, flag21=_, mode7=1):
    """State 0,5"""
    assert t800106000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag21, FlagState.On)
    """State 1"""
    TalkToPlayer(text5, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode7 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t800106000_x30(text4=80003300, flag8=1050302710, mode6=1):
    """State 0,5"""
    assert t800106000_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:80003300:"My thanks. I've been wanting to get my hands on this."
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag8, FlagState.On)
    """State 6"""
    return 0

def t800106000_x31(text3=_, mode5=1):
    """State 0,4"""
    assert t800106000_x2() and CheckSpecificPersonTalkHasEnded(0)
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

def t800106000_x32(text2=_, flag32=_, mode4=1):
    """State 0,5"""
    assert t800106000_x34() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag32, FlagState.On)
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

def t800106000_x33(text1=_, mode3=1):
    """State 0,4"""
    assert t800106000_x34() and CheckSpecificPersonTalkHasEnded(0)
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

def t800106000_x34():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t800106000_x35():
    """State 0,1"""
    assert t800106000_x10(machine1=1002, val7=1002)
    """State 2"""
    return 0

def t800106000_x36():
    """State 0,1"""
    assert t800106000_x1()
    """State 2"""
    return 0

def t800106000_x37():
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

def t800106000_x38(val1=802, flag1=1050309251, flag2=1050309252, flag3=1050309254, flag4=1050309255, flag5=1050309256,
                   flag6=1050309290, shop1=600501, shop2=600550, flag7=1050309297, flag8=1050302710, flag9=1050309298,
                   flag10=1050309294, flag11=1050309295, flag12=1050302715, flag13=1050302716, flag14=1050309260,
                   flag15=1050309261, z1=1050309265, flag16=1050309266, flag17=1050302718, flag18=1050309270, flag19=1050309271,
                   flag20=1050309272, flag21=1050309275, flag22=1050309276, flag23=1050309277, flag24=1050302719,
                   flag25=1042399243, flag26=1050302717):
    """State 0,1"""
    if not GetEventFlag(4980):
        """State 8"""
        if not GetEventFlag(4981) and not GetEventFlag(4982):
            """State 2"""
            if not GetEventFlag(flag1) or GetEventFlag(flag12):
                """State 3"""
                SetEventFlag(flag12, FlagState.On)
                """State 13"""
                assert t800106000_x43(flag1=flag1, flag2=flag2, flag3=flag3, flag6=flag6)
            else:
                """State 6"""
                SetEventFlag(flag10, FlagState.On)
                """State 5"""
                if not GetEventFlag(flag14) or GetEventFlag(flag13):
                    """State 4"""
                    SetEventFlag(flag13, FlagState.On)
                    """State 15"""
                    assert t800106000_x49(flag14=flag14, flag15=flag15, flag3=flag3, flag6=flag6)
                else:
                    """State 7"""
                    SetEventFlag(flag11, FlagState.On)
                    """State 10"""
                    if not GetEventFlag(flag25) and val1 == 800:
                        """State 17"""
                        assert t800106000_x57(flag25=flag25)
                    else:
                        """State 14"""
                        assert t800106000_x50(z1=z1, flag16=flag16, flag3=flag3, flag6=flag6, flag26=flag26)
        else:
            """State 16"""
            assert (t800106000_x55(flag17=flag17, flag18=flag18, flag19=flag19, flag20=flag20, flag21=flag21, flag22=flag22,
                    flag23=flag23, flag24=flag24, flag1=flag1, flag14=flag14, flag27=6000, flag28=6000, flag29=6000,
                    flag30=flag1, flag31=flag14))
            """State 9"""
            if not GetEventFlag(4982):
                pass
            else:
                Goto('L0')
        """State 11"""
        assert t800106000_x44(val1=val1, flag4=flag4, flag5=flag5, shop1=shop1, shop2=shop2, flag10=flag10, flag11=flag11)
    else:
        """State 12"""
        def ExitPause():
            SetEventFlag(flag7, FlagState.On)
            SetEventFlag(flag8, FlagState.On)
            SetEventFlag(flag9, FlagState.On)
        assert t800106000_x47(flag7=flag7, flag8=flag8, flag9=flag9)
    """State 18"""
    Label('L0')
    return 0

def t800106000_x39():
    """State 0,1"""
    assert t800106000_x33(text1=80003700, mode3=1)
    """State 2"""
    return 0

def t800106000_x40(flag35=1050309291, z2=4741, flag36=1050309297):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        """State 4"""
        if not GetEventFlag(4980):
            """State 2"""
            if not GetEventFlag(flag35):
                """State 3"""
                SetEventFlag(flag35, FlagState.On)
                """State 7"""
                call = t800106000_x33(text1=80090000, mode3=1)
                if call.Done():
                    break
                elif GetCurrentStateElapsedFrames() > 1 and IsPlayerAttacking():
                    pass
            else:
                """State 6"""
                call = t800106000_x33(text1=80003420, mode3=1)
                if call.Done():
                    break
                elif GetCurrentStateElapsedFrames() > 1 and IsPlayerAttacking():
                    pass
        else:
            """State 5"""
            SetEventFlag(flag36, FlagState.On)
            break
    """State 8"""
    return 0

def t800106000_x41(flag32=1050302710, flag33=1050309298, flag34=1050309297):
    """State 0,1"""
    SetEventFlag(4980, FlagState.On)
    t800106000_x48(flag32=flag32, flag33=flag33, flag34=flag34)
    def WhilePaused():
        GiveSpEffectToSelf(11020)
    Quit()
    """Unused"""
    """State 2"""
    return 0

def t800106000_x42():
    """State 0,1"""
    # talk:80003500:"Once I decipher that cryptogram, I'll be packing up shop again."
    # talk:80003501:"Don't worry, I'll leave a sign that shows where I've gone."
    # talk:80003502:"With any luck, I'll see you there, eh."
    assert t800106000_x33(text1=80003500, mode3=1)
    """State 2"""
    return 0

def t800106000_x43(flag1=1050309251, flag2=1050309252, flag3=1050309254, flag6=1050309290):
    """State 0,1"""
    if not GetEventFlag(flag1):
        """State 3"""
        if not GetEventFlag(4985):
            """State 6,2"""
            SetEventFlag(4985, FlagState.On)
            """State 11"""
            # talk:80000100:"You're a Tarnished, I can see it."
            # talk:80000101:"And I can also see..."
            # talk:80000102:"That you're not after my throat."
            # talk:80000103:"Then why not purchase a little something?"
            # talk:80000104:"I am Kalé. Purveyor of fine goods."
            assert t800106000_x29(text5=80000100, flag21=flag1, mode7=1)
        else:
            """State 7,8"""
            # talk:80000200:"What is it? Still going to purchase something?"
            assert t800106000_x29(text5=80000200, flag21=flag1, mode7=1)
    elif GetEventFlag(flag6) and not GetEventFlag(flag2):
        """State 4,9"""
        # talk:80000800:"You know, if you can spare the runes,"
        # talk:80000801:"you should buy yourself a crafting kit."
        # talk:80000802:"A crafting kit allows you to make basic items on your own."
        # talk:80000803:"Essential really, if you intend to survive out here for any duration."
        # talk:80000804:"The kit costs a bundle, and I admit, I do take my cut."
        # talk:80000805:"But the important thing is that you survive. Every customer counts, after all."
        assert t800106000_x29(text5=80000800, flag21=flag3, mode7=1)
    else:
        """State 5,10"""
        # talk:80000300:"Wait, weren't you...?"
        # talk:80000301:"Well, you're back. Care to buy something?"
        assert t800106000_x29(text5=80000300, flag21=flag2, mode7=1)
    """State 12"""
    return 0

def t800106000_x44(val1=802, flag4=1050309255, flag5=1050309256, shop1=600501, shop2=600550, flag10=1050309294,
                   flag11=1050309295):
    """State 0,7"""
    ClearPreviousMenuSelection()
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
        """State 3"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 6"""
            OpenRegularShop(shop1, shop2)
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 5"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 3:
            """State 9"""
            assert t800106000_x46(val1=val1, flag4=flag4, flag5=flag5)
        else:
            """State 8"""
            assert t800106000_x51(flag10=flag10, flag11=flag11)
            """State 10"""
            return 0

def t800106000_x45(flag4=1050309255, flag5=1050309256):
    """State 0,1"""
    if not GetEventFlag(flag4):
        """State 3,5"""
        assert t800106000_x29(text5=80006000, flag21=flag4, mode7=1)
    else:
        """State 4,6"""
        assert t800106000_x29(text5=80006100, flag21=flag5, mode7=1)
        """State 2"""
        SetEventFlag(flag4, FlagState.Off)
        SetEventFlag(flag5, FlagState.Off)
    """State 7"""
    return 0

def t800106000_x46(val1=802, flag4=1050309255, flag5=1050309256):
    """State 0,6"""
    if not GetEventFlag(4981) and not GetEventFlag(4982):
        """State 1"""
        if val1 == 800:
            """State 2,7"""
            assert t800106000_x45(flag4=flag4, flag5=flag5)
        elif val1 == 801:
            """State 3,8"""
            assert t800106000_x52(flag4=flag4, flag5=flag5)
        elif val1 == 802:
            """State 4,9"""
            assert t800106000_x53(flag4=flag4, flag5=flag5)
        else:
            """State 5"""
            pass
    else:
        """State 10"""
        assert t800106000_x31(text3=80006500, mode5=1)
    """State 11"""
    return 0

def t800106000_x47(flag7=1050309297, flag8=1050302710, flag9=1050309298):
    """State 0,2"""
    # talk:80003300:"My thanks. I've been wanting to get my hands on this."
    assert t800106000_x30(text4=80003300, flag8=flag8, mode6=1)
    """State 3"""
    assert t800106000_x32(text2=80003310, flag32=flag7, mode4=1) and CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    return 0
    """Unused"""
    """State 1"""
    SetEventFlag(flag9, FlagState.On)
    Quit()

def t800106000_x48(flag32=1050302710, flag33=1050309298, flag34=1050309297):
    """State 0,2"""
    if not GetEventFlag(flag32):
        """State 3"""
        if not GetEventFlag(flag33):
            """State 4"""
            SetEventFlag(flag33, FlagState.On)
            """State 5"""
            if not GetEventFlag(flag34):
                """State 7"""
                assert t800106000_x32(text2=80090100, flag32=flag32, mode4=1)
            else:
                """State 9"""
                assert t800106000_x32(text2=80090100, flag32=flag32, mode4=1)
        else:
            """State 6,8"""
            assert t800106000_x32(text2=80090300, flag32=flag32, mode4=1)
    else:
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 10"""
    return 0

def t800106000_x49(flag14=1050309260, flag15=1050309261, flag3=1050309254, flag6=1050309290):
    """State 0,1"""
    if not GetEventFlag(flag14):
        """State 4,7"""
        assert t800106000_x29(text5=80002000, flag21=flag14, mode7=1)
    elif GetEventFlag(flag6) and not GetEventFlag(flag15):
        """State 2,5"""
        # talk:80000800:"You know, if you can spare the runes,"
        # talk:80000801:"you should buy yourself a crafting kit."
        # talk:80000802:"A crafting kit allows you to make basic items on your own."
        # talk:80000803:"Essential really, if you intend to survive out here for any duration."
        # talk:80000804:"The kit costs a bundle, and I admit, I do take my cut."
        # talk:80000805:"But the important thing is that you survive. Every customer counts, after all."
        assert t800106000_x29(text5=80000800, flag21=flag3, mode7=1)
    else:
        """State 3,6"""
        assert t800106000_x29(text5=80002200, flag21=flag15, mode7=1)
    """State 8"""
    return 0

def t800106000_x50(z1=1050309265, flag16=1050309266, flag3=1050309254, flag6=1050309290, flag26=1050302717):
    """State 0,1"""
    if not GetEventFlag(flag26):
        """State 2,7"""
        assert t800106000_x29(text5=80004000, flag21=flag26, mode7=1)
    elif GetEventFlag(flag6) and not GetEventFlag(flag16):
        """State 3,5"""
        # talk:80000800:"You know, if you can spare the runes,"
        # talk:80000801:"you should buy yourself a crafting kit."
        # talk:80000802:"A crafting kit allows you to make basic items on your own."
        # talk:80000803:"Essential really, if you intend to survive out here for any duration."
        # talk:80000804:"The kit costs a bundle, and I admit, I do take my cut."
        # talk:80000805:"But the important thing is that you survive. Every customer counts, after all."
        assert t800106000_x29(text5=80000800, flag21=flag3, mode7=1)
    else:
        """State 4,6"""
        assert t800106000_x29(text5=80004200, flag21=flag16, mode7=1)
    """State 8"""
    return 0

def t800106000_x51(flag10=1050309294, flag11=1050309295):
    """State 0,3"""
    if not GetEventFlag(4981):
        """State 2"""
        if not GetEventFlag(flag10):
            """State 1"""
            if not DidYouDoSomethingInTheMenu(0):
                """State 5"""
                # talk:80000400:"Ah, it's you again."
                # talk:80000401:"Always a pleasure. Care to purchase anything?"
                assert t800106000_x31(text3=80000400, mode5=1)
            else:
                """State 6"""
                # talk:80000500:"Good-bye for now."
                assert t800106000_x31(text3=80000500, mode5=1)
        elif not GetEventFlag(flag11):
            """State 4"""
            if not DidYouDoSomethingInTheMenu(0):
                """State 7"""
                assert t800106000_x31(text3=80002400, mode5=1)
            else:
                """State 8"""
                assert t800106000_x31(text3=80002500, mode5=1)
        else:
            """State 9"""
            assert t800106000_x31(text3=80004400, mode5=1)
    else:
        """State 10"""
        assert t800106000_x31(text3=80010600, mode5=1)
    """State 11"""
    return 0

def t800106000_x52(flag4=1050309255, flag5=1050309256):
    """State 0,1"""
    if not GetEventFlag(flag4):
        """State 3,5"""
        assert t800106000_x29(text5=80106000, flag21=flag4, mode7=1)
    else:
        """State 4,6"""
        assert t800106000_x29(text5=80106100, flag21=flag5, mode7=1)
        """State 2"""
        SetEventFlag(flag4, FlagState.Off)
        SetEventFlag(flag5, FlagState.Off)
    """State 7"""
    return 0

def t800106000_x53(flag4=1050309255, flag5=1050309256):
    """State 0,1"""
    if not GetEventFlag(flag4):
        """State 3,5"""
        assert t800106000_x29(text5=80206000, flag21=flag4, mode7=1)
    else:
        """State 4,6"""
        assert t800106000_x29(text5=80206100, flag21=flag5, mode7=1)
        """State 2"""
        SetEventFlag(flag4, FlagState.Off)
        SetEventFlag(flag5, FlagState.Off)
    """State 7"""
    return 0

def t800106000_x54(flag17=1050302718, flag18=1050309270, flag19=1050309271, flag20=1050309272, flag1=1050309251,
                   flag14=1050309260, flag24=1050302719, flag27=6000, flag28=6000):
    """State 0,5"""
    if (not GetEventFlag(flag18) and not GetEventFlag(flag19) and not GetEventFlag(flag20)) or GetEventFlag(flag17):
        """State 11"""
        SetEventFlag(flag17, FlagState.On)
        """State 1"""
        if not GetEventFlag(flag1):
            """State 2"""
            if not GetEventFlag(flag18):
                """State 12"""
                assert t800106000_x29(text5=80010000, flag21=flag18, mode7=1)
            else:
                """State 13"""
                assert t800106000_x31(text3=80010500, mode5=1)
        elif not GetEventFlag(flag14):
            """State 3"""
            if not GetEventFlag(flag19):
                """State 14"""
                assert t800106000_x29(text5=80010100, flag21=flag19, mode7=1)
            else:
                """State 15"""
                assert t800106000_x31(text3=80010500, mode5=1)
        else:
            """State 4"""
            if not GetEventFlag(flag20):
                """State 16"""
                assert t800106000_x29(text5=80010200, flag21=flag20, mode7=1)
            else:
                """State 17"""
                assert t800106000_x31(text3=80010500, mode5=1)
    elif not GetEventFlag(flag27) or GetEventFlag(flag24):
        """State 6,9"""
        SetEventFlag(flag24, FlagState.On)
        """State 8"""
        if not GetEventFlag(flag27):
            """State 18"""
            assert t800106000_x29(text5=80010300, flag21=flag27, mode7=1)
        else:
            """State 19"""
            assert t800106000_x31(text3=80010500, mode5=1)
    else:
        """State 7,10"""
        if not GetEventFlag(flag28):
            """State 20"""
            assert t800106000_x29(text5=80010400, flag21=flag28, mode7=1)
        else:
            """State 21"""
            assert t800106000_x31(text3=80010500, mode5=1)
    """State 22"""
    return 0

def t800106000_x55(flag17=1050302718, flag18=1050309270, flag19=1050309271, flag20=1050309272, flag21=1050309275,
                   flag22=1050309276, flag23=1050309277, flag24=1050302719, flag1=1050309251, flag14=1050309260,
                   flag27=6000, flag28=6000, flag29=6000, flag30=1050309251, flag31=1050309260):
    """State 0,1"""
    if GetEventFlag(4981) and not GetEventFlag(4982):
        """State 2,4"""
        assert (t800106000_x54(flag17=flag17, flag18=flag18, flag19=flag19, flag20=flag20, flag1=flag1, flag14=flag14,
                flag24=flag24, flag27=flag27, flag28=flag28))
    else:
        """State 3"""
        assert t800106000_x56(flag29=flag29, flag21=flag21, flag22=flag22, flag23=flag23, flag1=flag30, flag14=flag31)
    """State 5"""
    return 0

def t800106000_x56(flag29=6000, flag21=1050309275, flag22=1050309276, flag23=1050309277, flag1=1050309251, flag14=1050309260):
    """State 0,5"""
    if (not GetEventFlag(flag21) and not GetEventFlag(flag22) and not GetEventFlag(flag23)) or GetEventFlag(flag29):
        """State 6"""
        SetEventFlag(flag29, FlagState.On)
        """State 1"""
        if not GetEventFlag(flag1):
            """State 2"""
            if not GetEventFlag(flag21):
                """State 8"""
                assert t800106000_x29(text5=80010700, flag21=flag21, mode7=1)
            else:
                """State 9"""
                assert t800106000_x31(text3=80011000, mode5=1)
        elif not GetEventFlag(flag1):
            """State 3"""
            if not GetEventFlag(flag22):
                """State 10"""
                assert t800106000_x29(text5=80010800, flag21=flag22, mode7=1)
            else:
                """State 11"""
                assert t800106000_x31(text3=80011000, mode5=1)
        else:
            """State 4"""
            if not GetEventFlag(flag23):
                """State 12"""
                assert t800106000_x29(text5=80010900, flag21=flag23, mode7=1)
            else:
                """State 13"""
                assert t800106000_x31(text3=80011000, mode5=1)
    else:
        """State 7,14"""
        assert t800106000_x31(text3=80011000, mode5=1)
    """State 15"""
    return 0

def t800106000_x57(flag25=1042399243):
    """State 0,2"""
    assert t800106000_x31(text3=80008000, mode5=1)
    """State 1"""
    AwardItemLot(60400)
    SetEventFlag(flag25, FlagState.On)
    assert not IsMenuOpen(MenuType.Bonfire)
    """State 3"""
    assert t800106000_x31(text3=80008100, mode5=1)
    """State 4"""
    return 0

