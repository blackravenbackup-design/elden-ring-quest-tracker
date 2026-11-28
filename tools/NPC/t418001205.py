# -*- coding: utf-8 -*-
def t418001205_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t418001205_x6(flag9=4443, flag10=4441, flag11=4442, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode3=1, mode4=1)
    Quit()

def t418001205_1000():
    """State 0,2,3"""
    assert t418001205_x38()
    """State 1"""
    EndMachine(1000)
    Quit()

def t418001205_2000():
    """State 0,2,3"""
    assert t418001205_x39()
    """State 1"""
    EndMachine(2000)
    Quit()

def t418001205_x0(actionbutton1=6000, flag13=6001, flag17=6000, flag18=6000, flag19=6000, flag20=6000, flag12=_):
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

def t418001205_x1():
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

def t418001205_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t418001205_x3(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t418001205_x4(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t418001205_x20()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t418001205_x1()
    else:
        """State 4,7"""
        call = t418001205_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t418001205_x1()
    """State 9"""
    return 0

def t418001205_x5():
    """State 0,1"""
    assert t418001205_x1()
    """State 2"""
    return 0

def t418001205_x6(flag9=4443, flag10=4441, flag11=4442, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000,
                  z4=1000000, mode3=1, mode4=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t418001205_x23(flag9=flag9, flag10=flag10, flag11=flag11, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag12=flag12, flag13=flag13, flag14=flag14,
                              flag15=flag15, flag16=flag16, z1=z1, z2=z2, z3=z3, z4=z4, mode3=mode3, mode4=mode4)
        assert IsClientPlayer()
        """State 1"""
        call = t418001205_x22()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t418001205_x7(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag12=6000, flag13=6001, flag14=6000,
                  flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode3=1, mode4=1):
    """State 0"""
    while True:
        """State 2"""
        call = t418001205_x10(actionbutton1=actionbutton1, flag12=flag12, flag13=flag13, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t418001205_x14(val1=val1, z1=z1)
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
        elif GetEventFlag(flag16):
            Goto('L0')
        elif GetEventFlag(flag14) and not GetEventFlag(flag15) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t418001205_x16(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t418001205_x27() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t418001205_x12(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t418001205_x8(val2=10, val3=12):
    """State 0,1"""
    call = t418001205_x18(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t418001205_x4(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t418001205_x9(flag9=4443, val2=10, val3=12):
    """State 0,8"""
    assert t418001205_x35()
    """State 1"""
    if GetEventFlag(flag9):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t418001205_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t418001205_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t418001205_x10(actionbutton1=6000, flag12=6000, flag13=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t418001205_x11(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t418001205_x0(actionbutton1=actionbutton1, flag13=flag13, flag17=6000, flag18=6000, flag19=6000,
                flag20=6000, flag12=flag12))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t418001205_x11(machine1=_, val6=_):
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

def t418001205_x12(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t418001205_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t418001205_x13()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t418001205_x28()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t418001205_x13():
    """State 0,1"""
    assert t418001205_x11(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t418001205_x14(val1=5, z1=1):
    """State 0,2"""
    assert t418001205_x24()
    """State 1"""
    call = t418001205_x15()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t418001205_x26()
    """State 4"""
    return 0

def t418001205_x15():
    """State 0,1"""
    assert t418001205_x11(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t418001205_x16(val5=12):
    """State 0,1"""
    call = t418001205_x17()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t418001205_x27()
    """State 3"""
    return 0

def t418001205_x17():
    """State 0,1"""
    assert t418001205_x11(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t418001205_x18(val2=10, val3=12):
    """State 0,5"""
    assert t418001205_x35()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t418001205_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t418001205_x29()
    """Unused"""
    """State 6"""
    return 0

def t418001205_x19():
    """State 0,2"""
    call = t418001205_x11(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t418001205_x20():
    """State 0,1"""
    assert t418001205_x11(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t418001205_x21():
    """State 0,1"""
    assert t418001205_x11(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t418001205_x22():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t418001205_x23(flag9=4443, flag10=4441, flag11=4442, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z1=1, z2=1000000, z3=1000000,
                   z4=1000000, mode3=1, mode4=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t418001205_x7(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag12=flag12, flag13=flag13, flag14=flag14, flag15=flag15, flag16=flag16, z1=z1,
                             z2=z2, z3=z3, z4=z4, mode3=mode3, mode4=mode4)
        if CheckSelfDeath() or GetEventFlag(flag9):
            """State 3"""
            Label('L0')
            call = t418001205_x9(flag9=flag9, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag9):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag10) or GetEventFlag(flag11):
            """State 2"""
            call = t418001205_x8(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag9):
                Goto('L0')
            elif not GetEventFlag(flag10) and not GetEventFlag(flag11):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t418001205_x34() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t418001205_x24():
    """State 0,1"""
    assert t418001205_x25()
    """State 2"""
    return 0

def t418001205_x25():
    """State 0,1"""
    assert t418001205_x11(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t418001205_x26():
    """State 0,1"""
    call = t418001205_x11(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t418001205_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t418001205_x27():
    """State 0,1"""
    call = t418001205_x11(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t418001205_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t418001205_x28():
    """State 0,1"""
    call = t418001205_x11(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t418001205_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t418001205_x29():
    """State 0,1"""
    call = t418001205_x11(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t418001205_x5()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t418001205_x30(text1=_, flag3=_, mode6=1):
    """State 0,5"""
    assert t418001205_x2() and CheckSpecificPersonTalkHasEnded(0)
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
    SetEventFlag(flag3, FlagState.On)
    """State 6"""
    return 0

def t418001205_x31(text6=118100000, mode5=1):
    """State 0,4"""
    assert t418001205_x32() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:118100000:"Ah, I thought I'd see you here."
    # talk:118100001:"It's been quite some time."
    # talk:118100002:"..."
    # talk:118100003:"It was never Kindly Miquella, was it? The Erdtree was leading you all along."
    # talk:118100004:"So that you might ascend to lordship."
    # talk:118100005:"Why come to these lands to begin with?"
    # talk:118100006:"I suppose it must be what his Eminence, or perhaps the Erdtree, desired all along?"
    # talk:118100007:"The clashing of the favoured lords, such that one would prevail?"
    # talk:118100008:"So be it."
    # talk:118100009:"If you insist upon facing Miquella the Kind,"
    # talk:118100010:"Then I will run you through, whoever you might be."
    # talk:118100011:"Don't tarry now."
    TalkToPlayer(text6, -1, -1, 1)
    """State 3"""
    if mode5 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t418001205_x32():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t418001205_x33():
    """State 0,1"""
    assert t418001205_x11(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t418001205_x34():
    """State 0,1"""
    assert t418001205_x1()
    """State 2"""
    return 0

def t418001205_x35():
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

def t418001205_x36(flag3=_, flag4=_, text2=_, text3=_):
    """State 0,1"""
    if not GetEventFlag(flag3):
        """State 2,4"""
        assert t418001205_x30(text1=text2, flag3=flag3, mode6=1)
    else:
        """State 3,5"""
        assert t418001205_x30(text1=text3, flag3=flag4, mode6=1)
    """State 6"""
    return 0

def t418001205_x37(flag6=_, flag7=_, text4=_, text5=_, mode2=1, flag8=_):
    """State 0,1"""
    if not GetEventFlag(flag6):
        """State 2,8"""
        assert t418001205_x30(text1=text4, flag3=flag6, mode6=1)
        """State 3"""
        if mode2 == 1:
            """State 4,5"""
            SetEventFlag(flag8, FlagState.On)
        else:
            """State 7"""
            pass
    else:
        """State 6,9"""
        assert t418001205_x30(text1=text5, flag3=flag7, mode6=1)
    """State 10"""
    return 0

def t418001205_x38():
    """State 0,1"""
    if GetEventFlag(4445):
        """State 2,5"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t418001205_x40()
    elif GetEventFlag(4446):
        """State 3,6"""
        SetEventFlagIf(GetEventFlag(4927), 2048452715, FlagState.Off)
        call = t418001205_x41()
        def WhilePaused():
            RequestAnimationIf(not GetEventFlag(4927), 90300, -1)
            RequestAnimationIf(GetEventFlag(4927) and not GetEventFlag(2048452715), 90305, -1)
        if call.Done():
            pass
        elif GetEventFlag(2048452710):
            """State 4,7"""
            assert t418001205_x2()
    """State 8"""
    return 0

def t418001205_x39():
    """State 0"""
    while Loop('mainloop'):
        """State 5"""
        if GetEventFlag(4445):
            """State 6,18"""
            # actionbutton:6000:"Talk"
            call = t418001205_x0(actionbutton1=6000, flag13=6001, flag17=6000, flag18=6000, flag19=6000, flag20=6000,
                                 flag12=12052740)
            if call.Done():
                break
            elif not GetEventFlag(4445):
                pass
        elif GetEventFlag(4446):
            """State 7"""
            while True:
                """State 19"""
                # actionbutton:6000:"Talk"
                call = t418001205_x0(actionbutton1=6000, flag13=6001, flag17=6000, flag18=6000, flag19=6000, flag20=6000,
                                     flag12=2048452710)
                if call.Done():
                    Break('mainloop')
                elif not GetEventFlag(4446):
                    Continue('mainloop')
                elif (not GetEventFlag(2048452717) and GetRelativeAngleBetweenSelfAndPlayer() < 150 and GetRelativeAngleBetweenPlayerAndSelf()
                      < 90 and GetDistanceToPlayer() < 2.5 and not GetEventFlag(4896)):
                    """State 12,14"""
                    SetEventFlag(2048452717, FlagState.On)
                elif (GetEventFlag(2048452717) and (GetRelativeAngleBetweenSelfAndPlayer() >= 150 or GetRelativeAngleBetweenPlayerAndSelf()
                      >= 90 or GetDistanceToPlayer() > 2.5)):
                    """State 13,15"""
                    SetEventFlag(2048452717, FlagState.Off)
    """State 22"""
    Label('L0')
    return 0
    """Unused"""
    """State 1"""
    Label('L1')
    Goto('L8')
    """State 2"""
    Label('L2')
    """State 3"""
    SetEventFlag(20019255, FlagState.On)
    """State 4"""
    Label('L3')
    Quit()
    """State 8"""
    Goto('L7')
    """State 9"""
    Label('L4')
    Goto('L9')
    """State 10"""
    Label('L5')
    Goto('L10')
    """State 11"""
    Label('L6')
    SetEventFlag(20019255, FlagState.On)
    Goto('L3')
    """State 16"""
    Label('L7')
    # actionbutton:6000:"Talk"
    call = t418001205_x0(actionbutton1=6000, flag13=6001, flag17=6000, flag18=6000, flag19=6000, flag20=6000, flag12=6001)
    if call.Done():
        Goto('L0')
    elif (GetEventFlag(4447) and not GetEventFlag(20019255) and GetDistanceToPlayer() < 30 and not IsCharacterDisabled()
          and GetCurrentStateElapsedTime() > 0.5):
        Goto('L1')
    """State 17"""
    Label('L8')
    # talk:118100000:"Ah, I thought I'd see you here."
    # talk:118100001:"It's been quite some time."
    # talk:118100002:"..."
    # talk:118100003:"It was never Kindly Miquella, was it? The Erdtree was leading you all along."
    # talk:118100004:"So that you might ascend to lordship."
    # talk:118100005:"Why come to these lands to begin with?"
    # talk:118100006:"I suppose it must be what his Eminence, or perhaps the Erdtree, desired all along?"
    # talk:118100007:"The clashing of the favoured lords, such that one would prevail?"
    # talk:118100008:"So be it."
    # talk:118100009:"If you insist upon facing Miquella the Kind,"
    # talk:118100010:"Then I will run you through, whoever you might be."
    # talk:118100011:"Don't tarry now."
    call = t418001205_x31(text6=118100000, mode5=1)
    def WhilePaused():
        GiveSpEffectToSelf(9625)
    if call.Done() and CheckSpecificPersonTalkHasEnded(0):
        Goto('L2')
    elif GetEventFlag(20012710):
        Goto('L4')
    elif GetDistanceToPlayer() > 35:
        Goto('L5')
    """State 20"""
    Label('L9')
    assert t418001205_x2()
    Goto('L3')
    """State 21"""
    Label('L10')
    assert t418001205_x2()
    Goto('L6')

def t418001205_x40():
    """State 0,1"""
    # talk:118010000:"Ahh, were you guided here by Kindly Miquella?"
    # talk:118010001:"I am Leda. And like you, I was guided by faith along his honourable path."
    # talk:118010002:"Touch the withered arm, and you too, will be transported."
    # talk:118010003:"To the realm of shadow where Miquella the Kind now dwells."
    # talk:118010004:"My compatriots are there already."
    # talk:118010005:"Like us, they have heard Kindly Miquella's call."
    # talk:118010006:"If you can find them, they are certain to lend you aid."
    # talk:118020000:"Come, now. Touch the withered arm, and travel to the realm of shadow."
    # talk:118020001:"I will not be far behind. May we meet again."
    assert t418001205_x37(flag6=12059255, flag7=12059256, text4=118010000, text5=118020000, mode2=1, flag8=12059262)
    """State 2"""
    return 0

def t418001205_x41():
    """State 0,1"""
    if not GetEventFlag(4927):
        """State 2,4"""
        assert t418001205_x42()
    else:
        """State 3,5"""
        assert t418001205_x43()
    """State 6"""
    return 0

def t418001205_x42():
    """State 0,3"""
    # talk:118035000:"Ah, finally we meet."
    # talk:118035001:"I am Leda. I missed my chance to speak with you last time,"
    # talk:118035002:"but you too must have been guided here by Kindly Miquella."
    # talk:118035003:"Have you met my compatriots?"
    # talk:118035004:"They were drawn here by Miquella the Kind, much like you, following the path he himself trod."
    # talk:118035005:"You must have been surprised to see such a band, each come from places far and wide..."
    # talk:118035006:"Doubtless they'd have all come to blows at first glance..."
    # talk:118035007:"Were it not for the charm Kindly Miquella put upon us."
    # talk:118035008:"That is what allows us to serve together."
    # talk:118035009:"The work of a living god."
    # talk:118030000:"Hello again."
    # talk:118030001:"Did you meet my compatriots?"
    # talk:118030002:"They're quite the congregation. From places as far and wide as you can imagine."
    # talk:118030003:"Doubtless they'd have all come to blows at first glance..."
    # talk:118030004:"Were it not for the charm Kindly Miquella put upon us."
    # talk:118030005:"This is what allows us to serve together."
    # talk:118030006:"The work of a living god."
    # talk:118031000:"We are all utterly captivated by Kindly Miquella."
    # talk:118031001:"It is what binds us together."
    assert (t418001205_x45(flag1=12059262, flag2=2048459275, flag3=2048459255, flag4=2048459257, text1=118035000,
            text2=118030000, text3=118031000, mode1=0, flag5=-1))
    """State 1"""
    if GetEventFlag(2049449210) or GetEventFlag(2046429210):
        """State 4"""
        assert t418001205_x44()
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t418001205_x43():
    """State 0,1"""
    if not GetEventFlag(2048459258) or (not GetEventFlag(2048459290) and not GetEventFlag(2048459293)):
        """State 2,8"""
        assert t418001205_x49()
    elif GetEventFlag(2048459290) and not GetEventFlag(2048459291):
        """State 3,6"""
        assert t418001205_x46()
    elif GetEventFlag(2048459293) and not GetEventFlag(2048459294):
        """State 4,7"""
        assert t418001205_x47()
    elif GetEventFlag(2048459294):
        """State 5,9"""
        # talk:118090000:"You are an odd one, aren't you."
        # talk:118090001:"The enchantment is broken, and yet you alone appear completely unchanged."
        # talk:118090002:"As if nothing was ever cast upon you."
        # talk:118090003:"..."
        # talk:118090004:"No matter."
        # talk:118090005:"If you found your way here, it was because Kindly Miquella wished it so."
        # talk:118090006:"But I am afraid this is our farewell."
        # talk:118090007:"When next we meet, let it be under the eyes of Miquella the Kind."
        # talk:118090008:"Good bye, comrade."
        # talk:118091000:"I'm afraid this is our farewell, comrade."
        # talk:118091001:"When next we meet, let it be under the eyes of Miquella the Kind."
        assert t418001205_x37(flag6=2048459271, flag7=2048459272, text4=118090000, text5=118091000, mode2=1, flag8=2048459297)
    """State 10"""
    return 0

def t418001205_x44():
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:24181007:"Ask about the silent monk"
    AddTalkListDataIf(GetEventFlag(2049449210), 70, 24181007, -1)
    # action:24181002:"Ask about the hornsent"
    AddTalkListDataIf(GetEventFlag(2046429210), 20, 24181002, -1)
    # action:24181006:"Leave"
    AddTalkListData(90, 24181006, -1)
    while True:
        """State 3"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 20:
            """State 5,8"""
            # talk:118033000:"Wondering about the hornsent, are you?"
            # talk:118033001:"True enough, in any other circumstance he'd be at our throats..."
            # talk:118033002:"Long ago, Queen Marika commanded Sir Messmer to purge the tower folk."
            # talk:118033003:"A cleansing by fire."
            # talk:118033004:"It's no wonder the hornsent holds the Erdtree in contempt."
            # talk:118033005:"That aside, man is by nature a creature of conquest."
            # talk:118033006:"And in this regard, the tower folk are no different."
            # talk:118033007:"They were never saints."
            # talk:118033008:"They just happened to be on the losing side of a war."
            # talk:118033009:"But it's still a wretched shame."
            assert t418001205_x30(text1=118033000, flag3=2048459281, mode6=1)
        elif GetTalkListEntryResult() == 70:
            """State 7,9"""
            # talk:118032000:"Oh, that man is known as Dane."
            # talk:118032001:"He's been in the service of Miquella the Kind longer than I."
            # talk:118032002:"He might be solemn of cheer, but is a fierce warrior nevertheless."
            # talk:118032003:"There's no cause for concern—"
            # talk:118032004:"Dane's reluctance to speak to you is no fault of your own."
            # talk:118032005:"We've been acquainted for quite some time, but even I am yet to hear his voice."
            # talk:118032006:"Perhaps one day."
            assert t418001205_x30(text1=118032000, flag3=2048459280, mode6=1)
        else:
            """State 6,10"""
            return 0

def t418001205_x45(flag1=12059262, flag2=2048459275, flag3=_, flag4=_, text1=_, text2=_, text3=_, mode1=_, flag5=_):
    """State 0,1"""
    if not GetEventFlag(flag1) and not GetEventFlag(flag2):
        """State 2,10"""
        assert t418001205_x30(text1=text1, flag3=flag3, mode6=1)
        """State 3"""
        SetEventFlag(flag2, FlagState.On)
    else:
        """State 4,11"""
        assert t418001205_x36(flag3=flag3, flag4=flag4, text2=text2, text3=text3)
    """State 8,5"""
    if not mode1 == 1:
        """State 6"""
        pass
    else:
        """State 7,9"""
        if not GetEventFlag(flag5):
            pass
        else:
            """State 13"""
            return 1
    """State 12"""
    return 0

def t418001205_x46():
    """State 0,1"""
    if not GetEventFlag(7623) and not GetEventFlag(9146):
        """State 2,6"""
        assert t418001205_x51()
    elif GetEventFlag(7623) and not GetEventFlag(2048459263):
        """State 3,7"""
        assert t418001205_x52()
    elif not GetEventFlag(7623) and GetEventFlag(9146) and not GetEventFlag(2048459265):
        """State 4,8"""
        assert t418001205_x53()
    elif GetEventFlag(2048459263) or GetEventFlag(2048459265):
        """State 5,9"""
        # talk:118061000:"I know I shouldn't let myself..."
        # talk:118061001:"But I suppose it's only natural to feel the weight of one's deeds at times like these."
        # talk:118061002:"There is plenty left to be done. And I will see to it."
        # talk:118062000:"Who else, I wonder...."
        # talk:118062001:"I don't enjoy casting suspicion on anyone I've called a comrade."
        # talk:118062002:"But it's a small sacrifice in the grand scheme of things. We must eradicate all doubt..."
        assert t418001205_x36(flag3=2048459266, flag4=-1, text2=118061000, text3=118062000)
    """State 10"""
    return 0

def t418001205_x47():
    """State 0,1"""
    if not GetEventFlag(4403) and not GetEventFlag(7621):
        """State 2,7"""
        # talk:118070000:"Ah, there you are."
        # talk:118070001:"I'm afraid Sir Ansbach will have to be next."
        # talk:118070002:"He insists that he's nothing but a worn-down, over-the-hill soldier."
        # talk:118070003:"But in his day, he was the feared commander of the Pureblood Knights,"
        # talk:118070004:"who cleaved open Miquella the Kind with his blood blade."
        # talk:118070005:"He claims he hasn't the spirit to take up his sword again,"
        # talk:118070006:"but I doubt it'll be very long..."
        # talk:118070007:"Before he recalls, as I have, the cascading sheets of blood."
        # talk:118070008:"I'm afraid he cannot be left to fester..."
        # talk:118071000:"I've come to a realisation..."
        # talk:118071001:"There's ample evidence... Without Kindly Miquella's influence..."
        # talk:118071002:"I'm quite mistrustful of others..."
        assert t418001205_x36(flag3=2048459267, flag4=2048459268, text2=118070000, text3=118071000)
    elif GetEventFlag(4403) and GetEventFlag(7621):
        """State 3,9"""
        assert t418001205_x48()
        """State 4"""
        SetEventFlag(2048459270, FlagState.On)
        """State 5"""
        SetEventFlag(2048459294, FlagState.On)
        """State 8"""
        # lot:105910:Retaliatory Crossed-Tree
        call = t418001205_x3(lot1=105910)
        if call.Done():
            pass
        elif GetCurrentStateElapsedTime() > 0.5:
            """State 6"""
            SetEventFlag(2048452715, FlagState.On)
            assert not IsMenuOpen(MenuType.Bonfire)
    """State 10"""
    return 0

def t418001205_x48():
    """State 0,1"""
    if not GetEventFlag(7623):
        """State 2,3"""
        if GetEventFlag(2045429209) or GetEventFlag(2045429210):
            """State 4,10"""
            # talk:118080100:"Ah, there you are."
            # talk:118080101:"I appreciate the help in battle."
            # talk:118080102:"Sir Ansbach must have considered it an honourable end, being felled by your hand."
            # talk:118080103:"After all, the good fellow held you in the highest regard."
            # talk:118080104:"When we speak of it, we may speak with pride—that we were Sir Ansbach's final adversaries."
            assert t418001205_x30(text1=118080100, flag3=2048459269, mode6=1)
        else:
            """State 5,11"""
            # talk:118081100:"Ah, there you are."
            # talk:118081101:"I appreciate the help in battle."
            # talk:118081102:"None can deny Sir Ansbach was truly a great man."
            # talk:118081103:"We can be proud, that we were the last opponents he ever faced."
            assert t418001205_x30(text1=118081100, flag3=2048459269, mode6=1)
    else:
        """State 6,7"""
        if GetEventFlag(2045429209) or GetEventFlag(2045429210):
            """State 8,12"""
            # talk:118080000:"Ah, there you are."
            # talk:118080001:"I owe you for your help in battle, once again."
            # talk:118080002:"Sir Ansbach must have considered it an honourable end, being felled by your hand."
            # talk:118080003:"After all, the good fellow held you in the highest regard."
            # talk:118080004:"When we speak of it, we may speak with pride—that we were Sir Ansbach's final adversaries."
            assert t418001205_x30(text1=118080000, flag3=2048459269, mode6=1)
        else:
            """State 9,13"""
            # talk:118081000:"Ah, there you are."
            # talk:118081001:"I owe you for your help in battle, once again."
            # talk:118081002:"None can deny Sir Ansbach was truly a great man."
            # talk:118081003:"We can be proud, that we were the last opponents he ever faced."
            assert t418001205_x30(text1=118081000, flag3=2048459269, mode6=1)
    """State 14"""
    return 0

def t418001205_x49():
    """State 0,4"""
    if not GetEventFlag(2048459278):
        """State 7"""
        # talk:118042000:"Ah, finally we meet."
        # talk:118042001:"I am Leda. I missed my chance to speak with you last time,"
        # talk:118042002:"but you too must have been guided here by Miquella the Kind."
        # talk:118042003:"Then you must have felt it. Tender Miquella's enchantment has broken."
        # talk:118042004:"But while my devotion to Kindly Miquella remains unchanged,"
        # talk:118042005:"by my troth, I am not so sure about the others."
        # talk:118042006:"No, wait. Perhaps this is a blessing in disguise."
        # talk:118042007:"I can wield my sword to cull the undeserving, those unfit to bask in Miquella the Kind's presence."
        # talk:118042008:"I should've thought of this earlier."
        # talk:118040000:"Oh, hello."
        # talk:118040001:"Did you feel it? Miquella the Kind's enchantment appears to have broken."
        # talk:118040002:"But while my devotion to Kindly Miquella remains unchanged,"
        # talk:118040003:"by my troth, I am not so sure about the others."
        # talk:118040004:"No, wait. Perhaps this is a blessing in disguise."
        # talk:118040005:"I can wield my sword to cull the undeserving, those unfit to bask in Tender Miquella's presence."
        # talk:118040006:"I should've thought of this earlier."
        # talk:118041000:"Right. It's time to begin ferreting out...."
        # talk:118041001:"Those of us who don't deserve to be at Kindly Miquella's side..."
        call = t418001205_x45(flag1=12059262, flag2=2048459275, flag3=2048459258, flag4=2048459260, text1=118042000,
                              text2=118040000, text3=118041000, mode1=1, flag5=2048459260)
        if call.Get() == 0:
            """State 1"""
            pass
        elif call.Get() == 1:
            """State 2"""
            if ((GetEventFlag(2048439206) and not GetEventFlag(2048459277)) or (GetEventFlag(2046429210) and not
                GetEventFlag(2048459278) and not GetEventFlag(21019205))):
                """State 3,9"""
                assert t418001205_x50()
            else:
                """State 6"""
                pass
    else:
        """State 5,8"""
        # talk:118047000:"Allow me some time to mull it over."
        assert t418001205_x30(text1=118047000, flag3=2048459279, mode6=1)
    """State 10"""
    return 0

def t418001205_x50():
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:24180000:"Suggest Thiollier"
    AddTalkListDataIf(GetEventFlag(2048439206) and not GetEventFlag(2048459277), 1, 24180000, -1)
    # action:24180001:"Suggest the hornsent"
    AddTalkListDataIf(GetEventFlag(2046429210) and not GetEventFlag(2048459278) and not GetEventFlag(21019205),
                      2, 24180001, -1)
    # action:24180002:"Make no suggestion"
    AddTalkListData(3, 24180002, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,8"""
        # talk:118045000:"Thiollier, hmm."
        # talk:118045001:"It's true, his devotion to St. Trina is plain to see."
        # talk:118045002:"I fear his vows to Miquella the Kind are merely secondary."
        # talk:118045003:"But for this very reason, Thiollier is incapable of betrayal."
        # talk:118045004:"St. Trina's love for Kind Miquella is boundless."
        # talk:118045005:"She is, after all, his other half. Or perhaps her feelings go beyond even that."
        # talk:118045006:"Even if she was left behind, I doubt her heart would waver."
        assert t418001205_x30(text1=118045000, flag3=2048459277, mode6=1)
    elif GetTalkListEntryResult() == 2:
        """State 6,9"""
        # talk:118046000:"The hornsent, hmm."
        # talk:118046001:"On one hand, he trusts Miquella the Kind to bring salvation to his people."
        # talk:118046002:"With the enchantment lifted, his vengeful passions may once again ignite, but surely he'd be mindful of Kindly Miquella's promise..."
        # talk:118046003:"On the other hand, the hornsent does present his own dangers."
        # talk:118046004:"Perhaps your concerns are well-founded after all."
        # talk:118046005:"Allow me some time to mull it over."
        assert t418001205_x30(text1=118046000, flag3=2048459278, mode6=1)
    else:
        """State 7"""
        pass
    """State 10"""
    return 0

def t418001205_x51():
    """State 0,1"""
    if not GetEventFlag(2048459261):
        """State 2,3"""
        if not GetEventFlag(2048459278):
            """State 4,8"""
            # talk:118050000:"Oh, there you are."
            # talk:118050001:"I've made up my mind—"
            # talk:118050002:"The hornsent will be eliminated."
            # talk:118050003:"If he were to point his blade at Sir Messmer or Queen Marika, perhaps it would not matter."
            # talk:118050004:"But vengeance changes a man."
            # talk:118050005:"And one day, his blade may turn towards Miquella the Kind."
            # talk:118050006:"Kindly Miquella is, after all, the true golden child."
            # talk:118050007:"Even if he discards every last drop of his being,"
            # talk:118050008:"his lineage will always remain."
            assert t418001205_x30(text1=118050000, flag3=2048459261, mode6=1)
        else:
            """State 5,9"""
            # talk:118051000:"Oh, there you are."
            # talk:118051001:"It took me long enough, I know, but I've made my decision."
            # talk:118051002:"I believe it wisest to eliminate the hornsent."
            # talk:118051003:"If he were to point his blade at Sir Messmer or Queen Marika, perhaps it would not matter."
            # talk:118051004:"But vengeance changes a man."
            # talk:118051005:"And one day, his blade may turn towards Miquella the Kind."
            # talk:118051006:"Kindly Miquella is, after all, the true golden child."
            # talk:118051007:"Even if he discards every last drop of his being,"
            # talk:118051008:"his lineage will always remain."
            assert t418001205_x30(text1=118051000, flag3=2048459261, mode6=1)
    elif not GetEventFlag(2048459262):
        """State 6,10"""
        # talk:118052000:"I believe the hornsent suspects what I have in mind."
        # talk:118052001:"He never placed his full trust in me, even under the effect of Kindly Miquella's spell."
        # talk:118052002:"He must've recognised something. The scent of the killer that slept within me."
        # talk:118052003:"The stench of crusted blood."
        assert t418001205_x30(text1=118052000, flag3=2048459262, mode6=1)
    else:
        """State 7,11"""
        # talk:118053000:"I will follow the hornsent."
        # talk:118053001:"To have his revenge on Sir Messmer, there is only one place he will go."
        # talk:118053002:"The black keep."
        assert t418001205_x30(text1=118053000, flag3=2048459282, mode6=1)
    """State 12"""
    return 0

def t418001205_x52():
    """State 0,2,4"""
    # talk:118060000:"Oh, there you are."
    # talk:118060001:"Well fought. You have my gratitude."
    # talk:118060002:"He was never going to see eye to eye with us,"
    # talk:118060003:"but his words were ill-founded."
    # talk:118060004:"It was hard to hear, I know."
    assert t418001205_x30(text1=118060000, flag3=2048459263, mode6=1)
    """State 1"""
    SetEventFlag(2048459264, FlagState.On)
    """State 5"""
    # lot:105900:Lacerating Crossed-Tree
    call = t418001205_x3(lot1=105900)
    if call.Done():
        pass
    elif GetCurrentStateElapsedTime() > 0.5:
        """State 3"""
        SetEventFlag(2048452715, FlagState.On)
        assert not IsMenuOpen(MenuType.Bonfire)
    """State 6"""
    return 0

def t418001205_x53():
    """State 0,1"""
    if not GetEventFlag(2048459261):
        """State 2,3"""
        if not GetEventFlag(2048459278):
            """State 4,17"""
            # talk:118041000:"Right. It's time to begin ferreting out...."
            # talk:118041001:"Those of us who don't deserve to be at Kindly Miquella's side..."
            assert t418001205_x30(text1=118041000, flag3=2048459260, mode6=1)
        else:
            """State 5,6"""
            if GetEventFlag(21019215):
                """State 7,13"""
                # talk:118055000:"Oh, there you are."
                # talk:118055001:"It took me long enough, I know, but I've made my decision."
                # talk:118055002:"I'm going to leave the hornsent to his own devices."
                # talk:118055003:"With his grudge against Sir Messmer settled, his blade is bent by madness."
                # talk:118055004:"Wherever he goes he won't last long. I needn't bother with him."
                # talk:118055005:"Unruly emotions only lead to misfortune."
                # talk:118055006:"All the more reason we need someone like Miquella the Kind."
                assert t418001205_x30(text1=118055000, flag3=2048459265, mode6=1)
            else:
                """State 8,14"""
                # talk:118056000:"Oh, there you are."
                # talk:118056001:"It took me long enough, I know, but I've made my decision."
                # talk:118056002:"I'm going to leave the hornsent to his own devices."
                # talk:118056003:"With the object of his vengeance gone, his blade has grown dull."
                # talk:118056004:"In that state, I don't imagine he will ever fight again. I needn't bother with him."
                # talk:118056005:"Lest, of course, another target for his retribution should appear."
                assert t418001205_x30(text1=118056000, flag3=2048459265, mode6=1)
    else:
        """State 9,10"""
        if GetEventFlag(21019215):
            """State 11,15"""
            # talk:118065000:"Oh, there you are."
            # talk:118065001:"I've made up my mind—"
            # talk:118065002:"The hornsent is no longer a mortal danger."
            # talk:118065003:"With his grudge against Sir Messmer settled, his blade is bent by madness."
            # talk:118065004:"Wherever he goes he won't last long. I needn't bother with him."
            # talk:118065005:"Unruly emotions only lead to misfortune."
            # talk:118065006:"All the more reason we need someone like Miquella the Kind."
            assert t418001205_x30(text1=118065000, flag3=2048459265, mode6=1)
        else:
            """State 12,16"""
            # talk:118066000:"Oh, there you are."
            # talk:118066001:"I've made up my mind—"
            # talk:118066002:"The hornsent is no longer a mortal danger."
            # talk:118066003:"With the object of his vengeance gone, his blade has grown dull."
            # talk:118066004:"In that state, I don't imagine he will ever fight again. I needn't bother with him."
            # talk:118066005:"Lest, of course, another target for his retribution should appear."
            assert t418001205_x30(text1=118066000, flag3=2048459265, mode6=1)
    """State 18"""
    return 0

