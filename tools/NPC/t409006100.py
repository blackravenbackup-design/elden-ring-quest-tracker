# -*- coding: utf-8 -*-
def t409006100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t409006100_x5(flag9=4323, flag10=4321, flag11=4322, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z2=1, z3=1000000, z4=1000000,
                  z5=1000000, mode1=1, mode2=1)
    Quit()

def t409006100_1000():
    """State 0,2,3"""
    assert t409006100_x38()
    """State 1"""
    EndMachine(1000)
    Quit()

def t409006100_1103():
    """State 0,2,3"""
    assert t409006100_x39()
    """State 1"""
    EndMachine(1103)
    Quit()

def t409006100_1201():
    """State 0,1,3"""
    assert t409006100_x40()
    """State 2"""
    EndMachine(1201)
    Quit()

def t409006100_2000():
    """State 0,2,3"""
    assert t409006100_x41()
    """State 1"""
    EndMachine(2000)
    Quit()

def t409006100_x0(actionbutton1=6000, flag13=6001, flag17=6000, flag18=6000, flag19=6000, flag20=6000, flag12=_):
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

def t409006100_x1():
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

def t409006100_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t409006100_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t409006100_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t409006100_x1()
    else:
        """State 4,7"""
        call = t409006100_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t409006100_x1()
    """State 9"""
    return 0

def t409006100_x4():
    """State 0,1"""
    assert t409006100_x1()
    """State 2"""
    return 0

def t409006100_x5(flag9=4323, flag10=4321, flag11=4322, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z2=1, z3=1000000, z4=1000000,
                  z5=1000000, mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t409006100_x22(flag9=flag9, flag10=flag10, flag11=flag11, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag12=flag12, flag13=flag13, flag14=flag14,
                              flag15=flag15, flag16=flag16, z2=z2, z3=z3, z4=z4, z5=z5, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t409006100_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t409006100_x6(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag12=6000, flag13=6001, flag14=6000,
                  flag15=6000, flag16=6000, z2=1, z3=1000000, z4=1000000, z5=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t409006100_x9(actionbutton1=actionbutton1, flag12=flag12, flag13=flag13, z3=z3, z4=z4, z5=z5)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t409006100_x13(val1=val1, z2=z2)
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
        elif GetEventFlag(flag16):
            Goto('L0')
        elif GetEventFlag(flag14) and not GetEventFlag(flag15) and GetDistanceToPlayer() < val4:
            """State 5"""
            call = t409006100_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t409006100_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t409006100_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t409006100_x7(val2=10, val3=12):
    """State 0,1"""
    call = t409006100_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t409006100_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t409006100_x8(flag9=4323, val2=10, val3=12):
    """State 0,8"""
    assert t409006100_x34()
    """State 1"""
    if GetEventFlag(flag9):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t409006100_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t409006100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t409006100_x9(actionbutton1=6000, flag12=6000, flag13=6001, z3=1000000, z4=1000000, z5=1000000):
    """State 0,1"""
    call = t409006100_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t409006100_x0(actionbutton1=actionbutton1, flag13=flag13, flag17=6000, flag18=6000, flag19=6000,
                flag20=6000, flag12=flag12))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t409006100_x10(machine1=_, val6=_):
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

def t409006100_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t409006100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t409006100_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t409006100_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t409006100_x12():
    """State 0,1"""
    assert t409006100_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t409006100_x13(val1=5, z2=1):
    """State 0,2"""
    assert t409006100_x23()
    """State 1"""
    call = t409006100_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t409006100_x25()
    """State 4"""
    return 0

def t409006100_x14():
    """State 0,1"""
    assert t409006100_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t409006100_x15(val5=12):
    """State 0,1"""
    call = t409006100_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t409006100_x26()
    """State 3"""
    return 0

def t409006100_x16():
    """State 0,1"""
    assert t409006100_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t409006100_x17(val2=10, val3=12):
    """State 0,5"""
    assert t409006100_x34()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t409006100_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t409006100_x28()
    """Unused"""
    """State 6"""
    return 0

def t409006100_x18():
    """State 0,2"""
    call = t409006100_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t409006100_x19():
    """State 0,1"""
    assert t409006100_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t409006100_x20():
    """State 0,1"""
    assert t409006100_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t409006100_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t409006100_x22(flag9=4323, flag10=4321, flag11=4322, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag12=6000, flag13=6001, flag14=6000, flag15=6000, flag16=6000, z2=1, z3=1000000, z4=1000000,
                   z5=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t409006100_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag12=flag12, flag13=flag13, flag14=flag14, flag15=flag15, flag16=flag16, z2=z2,
                             z3=z3, z4=z4, z5=z5, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag9):
            """State 3"""
            Label('L0')
            call = t409006100_x8(flag9=flag9, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag9):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag10) or GetEventFlag(flag11):
            """State 2"""
            call = t409006100_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag9):
                Goto('L0')
            elif not GetEventFlag(flag10) and not GetEventFlag(flag11):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t409006100_x33() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t409006100_x23():
    """State 0,1"""
    assert t409006100_x24()
    """State 2"""
    return 0

def t409006100_x24():
    """State 0,1"""
    assert t409006100_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t409006100_x25():
    """State 0,1"""
    call = t409006100_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t409006100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t409006100_x26():
    """State 0,1"""
    call = t409006100_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t409006100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t409006100_x27():
    """State 0,1"""
    call = t409006100_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t409006100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t409006100_x28():
    """State 0,1"""
    call = t409006100_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t409006100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t409006100_x29(text1=_, flag4=_, mode4=1):
    """State 0,5"""
    assert t409006100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag4, FlagState.On)
    """State 6"""
    return 0

def t409006100_x30(text6=_, mode3=1):
    """State 0,4"""
    assert t409006100_x31() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text6, -1, -1, 1)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t409006100_x31():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t409006100_x32():
    """State 0,1"""
    assert t409006100_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t409006100_x33():
    """State 0,1"""
    assert t409006100_x1()
    """State 2"""
    return 0

def t409006100_x34():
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

def t409006100_x35(flag7=_, flag8=_, text4=_, text5=_):
    """State 0,1"""
    if not GetEventFlag(flag7):
        """State 2,4"""
        assert t409006100_x29(text1=text4, flag4=flag7, mode4=1)
    else:
        """State 3,5"""
        assert t409006100_x29(text1=text5, flag4=flag8, mode4=1)
    """State 6"""
    return 0

def t409006100_x36(flag4=_, flag5=_, flag6=_, text1=_, text2=_, text3=_):
    """State 0,1"""
    if not GetEventFlag(flag4):
        """State 2,5"""
        assert t409006100_x29(text1=text1, flag4=flag4, mode4=1)
    elif not GetEventFlag(flag5):
        """State 3,6"""
        assert t409006100_x29(text1=text2, flag4=flag5, mode4=1)
    else:
        """State 4,7"""
        assert t409006100_x29(text1=text3, flag4=flag6, mode4=1)
    """State 8"""
    return 0

def t409006100_x37(action1=24090000, action2=24090001):
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:24090000:"Tell her you were attacked by a Swordhand of Night underground"
    AddTalkListData(1, action1, -1)
    # action:24090001:"Say nothing"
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

def t409006100_x38():
    """State 0,1"""
    if GetEventFlag(2051459205):
        """State 2,14"""
        if GetEventFlag(4325):
            """State 15,3"""
            if GetEventFlag(2050400600) or GetEventFlag(2053460600):
                """State 4,5"""
                if GetEventFlag(2053460600) and GetEventFlag(2050400600):
                    """State 6,19"""
                    def WhilePaused():
                        RequestAnimation(90300, -1)
                    assert t409006100_x44()
                else:
                    """State 9,11"""
                    if GetEventFlag(2051459208):
                        """State 12,18"""
                        def WhilePaused():
                            RequestAnimation(90300, -1)
                        assert t409006100_x43()
                    else:
                        """State 13,17"""
                        Label('L0')
                        def WhilePaused():
                            RequestAnimation(90300, -1)
                        assert t409006100_x42()
            else:
                """State 8"""
                Goto('L0')
            """State 10"""
            SetEventFlag(2051459726, FlagState.On)
        elif GetEventFlag(4326):
            """State 16,20"""
            assert t409006100_x50()
    else:
        """State 7"""
        pass
    """State 21"""
    return 0

def t409006100_x39():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(2051459743):
            """State 2,7"""
            SetEventFlag(2051459747, FlagState.On)
            """State 5"""
            SetEventFlag(2051452726, FlagState.Off)
        elif GetEventFlag(2051459744):
            break
        else:
            """State 4"""
            if True:
                continue
            else:
                pass
        """State 9"""
        Label('L0')
        return 0
    """State 3,8"""
    SetEventFlag(2051459748, FlagState.On)
    """State 6"""
    SetEventFlag(2051459742, FlagState.On)
    Goto('L0')

def t409006100_x40():
    """State 0,9"""
    assert t409006100_x4()
    """State 1"""
    if GetEventFlag(2051459743):
        """State 2,7"""
        SetEventFlag(2051459747, FlagState.On)
        """State 5"""
        SetEventFlag(2051452726, FlagState.Off)
    elif GetEventFlag(2051459744):
        """State 3,8"""
        SetEventFlag(2051459748, FlagState.On)
        """State 6"""
        SetEventFlag(2051459742, FlagState.On)
    else:
        """State 4"""
        pass
    """State 10"""
    return 0

def t409006100_x41():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    assert (t409006100_x0(actionbutton1=6000, flag13=6001, flag17=6000, flag18=6000, flag19=6000, flag20=6000,
            flag12=2051459742))
    """State 2"""
    return 0

def t409006100_x42():
    """State 0,1"""
    # talk:109010000:"I've no interest in small talk."
    # talk:109010001:"My only concerns are the concerns of Count Ymir."
    # talk:109010002:"And you are not among them."
    # talk:109020000:"Only, there is one thing I will say."
    # talk:109020001:"Count Ymir's kindness is a gift. Should you cross him,"
    # talk:109020002:"you will sorely regret it."
    # talk:109021000:"Be gone."
    # talk:109021001:"There is nothing more to say."
    assert (t409006100_x36(flag4=2051459705, flag5=2051459706, flag6=2051459707, text1=109010000, text2=109020000,
            text3=109021000))
    """State 2"""
    return 0

def t409006100_x43():
    """State 0,11"""
    if not GetEventFlag(2051459715):
        """State 12,2"""
        if GetEventFlag(2051459726):
            """State 3,5"""
            if not GetEventFlag(2051459719):
                """State 6,20"""
                # talk:109030000:"How did you..."
                # talk:109030001:"Did Count Ymir reward you with that?"
                # talk:109030002:"Hmm."
                # talk:109030003:"Then I see you have gained his trust."
                # talk:109030004:"And therefore, mine."
                # talk:109030005:"I am Jolán. The Night is yours now to wield."
                # talk:109031000:"Don't get the wrong idea."
                # talk:109031001:"We are neither friends nor confidantes."
                # talk:109031002:"I am merely honouring Count Ymir's wishes."
                # talk:109032000:"Enough of you."
                assert (t409006100_x36(flag4=2051459708, flag5=2051459713, flag6=2051459709, text1=109030000, text2=109031000,
                        text3=109032000))
            else:
                """State 7,18"""
                # talk:109031000:"Don't get the wrong idea."
                # talk:109031001:"We are neither friends nor confidantes."
                # talk:109031002:"I am merely honouring Count Ymir's wishes."
                # talk:109032000:"Enough of you."
                assert t409006100_x35(flag7=2051459713, flag8=2051459709, text4=109031000, text5=109032000)
            """State 8"""
            if GetEventFlag(2051459721) and GetEventFlag(2051459709):
                """State 9,21"""
                assert t409006100_x45()
                """State 14"""
                if not GetEventFlag(2051459715):
                    """State 15"""
                    pass
                else:
                    """State 16,17"""
                    SetEventFlag(2051459704, FlagState.On)
            else:
                """State 10"""
                pass
        else:
            """State 4,19"""
            # talk:109035000:"Well, well, what is that..."
            # talk:109035001:"A reward from Count Ymir?"
            # talk:109035002:"Huh..."
            # talk:109035003:"If the Count has placed his trust in you, then so shall I."
            # talk:109035004:"I am Jolán. The Night is yours now to wield."
            assert t409006100_x29(text1=109035000, flag4=2051459719, mode4=1)
    else:
        """State 13,22"""
        # talk:109056000:"I will say this much."
        # talk:109056001:"I am in your debt."
        # talk:109056002:"But I will hear no more."
        # talk:109056003:"I have one star alone."
        # talk:109056004:"And only his words will do..."
        # talk:109057000:"Be on your way."
        # talk:109057001:"I will hear no more about this."
        assert t409006100_x35(flag7=2051459717, flag8=2051459718, text4=109056000, text5=109057000)
    """State 23"""
    return 0
    """Unused"""
    """State 1"""
    SetEventFlag(2051459722, FlagState.On)
    Quit()

def t409006100_x44():
    """State 0,10"""
    if not GetEventFlag(2051459715) or GetEventFlag(2051459704):
        """State 11,1"""
        if GetEventFlag(2051459726):
            """State 3,4"""
            if not GetEventFlag(2051459720):
                """State 5,6"""
                if not GetEventFlag(2051459710):
                    """State 7,17"""
                    # talk:109040000:"I told you once."
                    # talk:109040001:"I've no interest in companionship."
                    # talk:109040002:"But I must admit."
                    # talk:109040003:"Count Ymir did seem very pleased."
                    # talk:109040004:"Perhaps an exception is in order."
                    assert t409006100_x29(text1=109040000, flag4=2051459710, mode4=1)
                    Goto('L0')
                else:
                    pass
            else:
                pass
            """State 8,15"""
            # talk:109050000:"Ymir is a shining star."
            # talk:109050001:"In our eyes, the only star upon the black canvas of the night."
            # talk:109050002:"Our meeting with the Count taught us of the star-draped sky."
            # talk:109050003:"We know that we cannot reach out to touch it."
            # talk:109050004:"But we can peer up at its brilliance, and heed its guidance."
            # talk:109050005:"We will never again lose our way in the night."
            # talk:109051000:"I have spoken far too freely."
            # talk:109051001:"Pay me no mind. Let us focus on our shared purpose."
            # talk:109051002:"Our service to Count Ymir."
            # talk:109052000:"Now, be on your way."
            assert (t409006100_x36(flag4=2051459711, flag5=2051459714, flag6=2051459712, text1=109050000, text2=109051000,
                    text3=109052000))
            """State 12"""
            if GetEventFlag(2051459721) and GetEventFlag(2051459712) and not GetEventFlag(2051459715):
                """State 13,19"""
                assert t409006100_x45()
            else:
                """State 14"""
                pass
        else:
            """State 2,16"""
            # talk:109045000:"Ahh, who have we here...?"
            # talk:109045001:"Count Ymir seemed very pleased."
            # talk:109045002:"And for that, I express my gratitude."
            # talk:109045003:"I am Jolán. Loyal to Count Ymir."
            # talk:109045004:"The Night is yours now to wield."
            assert t409006100_x29(text1=109045000, flag4=2051459720, mode4=1)
    else:
        """State 9,18"""
        # talk:109056000:"I will say this much."
        # talk:109056001:"I am in your debt."
        # talk:109056002:"But I will hear no more."
        # talk:109056003:"I have one star alone."
        # talk:109056004:"And only his words will do..."
        # talk:109057000:"Be on your way."
        # talk:109057001:"I will hear no more about this."
        assert t409006100_x35(flag7=2051459717, flag8=2051459718, text4=109056000, text5=109057000)
    """State 20"""
    Label('L0')
    return 0

def t409006100_x45():
    """State 0,4"""
    # action:24090000:"Tell her you were attacked by a Swordhand of Night underground"
    # action:24090001:"Say nothing"
    call = t409006100_x37(action1=24090000, action2=24090001)
    if call.Get() == 0:
        """State 1,5"""
        # talk:109055500:"Stop."
        # talk:109055501:"What did you just say?"
        # talk:109055502:"Hmmm."
        # talk:109055503:"Wait, no. Say nothing."
        # talk:109055504:"I have one star alone."
        # talk:109055505:"And only his words will do..."
        assert t409006100_x29(text1=109055500, flag4=2051459715, mode4=1)
    elif call.Get() == 1:
        """State 2"""
        pass
    elif call.Get() == 2:
        """State 3"""
        pass
    """State 6"""
    return 0

def t409006100_x46(flag1=2051459727, flag2=2051459728, flag3=2051459729, z1=0):
    """State 0"""
    while True:
        """State 2"""
        if GetEventFlag(flag1):
            """State 8,11"""
            call = t409006100_x48(flag3=flag3)
            if call.Done():
                pass
            elif not GetEventFlag(flag1):
                break
        elif GetEventFlag(flag3):
            """State 9"""
            break
    """State 3,4"""
    if not GetEventFlag(flag3):
        """State 6"""
        while True:
            """State 1"""
            assert GetEventFlag(flag2)
            """State 10"""
            call = t409006100_x47(z1=z1)
            if call.Done():
                pass
            elif not GetEventFlag(flag2):
                break
        """State 7"""
    else:
        """State 5"""
        pass
    """State 12"""
    return 0

def t409006100_x47(z1=0):
    """State 0"""
    while True:
        """State 1"""
        def WhilePaused():
            TurnCharacterToFaceEntity(90011, 10000, z1, -1)
        assert GetCurrentStateElapsedFrames() > 1
    """Unused"""
    """State 2"""
    return 0

def t409006100_x48(flag3=2051459729):
    """State 0"""
    while True:
        """State 5,3"""
        if GetRelativeAngleBetweenSelfAndPlayer() < 40:
            """State 1,4"""
            SetEventFlag(flag3, FlagState.On)
        else:
            """State 2,6"""
            SetEventFlag(flag3, FlagState.Off)
    """Unused"""
    """State 7"""
    return 0

def t409006100_x49():
    """State 0,1"""
    assert GetEventFlag(2051452721) and GetEventFlag(2051452724)
    """State 4"""
    SetEventFlag(2051459730, FlagState.On)
    """State 2"""
    assert GetCurrentStateElapsedTime() > 3
    """State 3"""
    assert GetCurrentStateElapsedTime() > 3
    """State 5"""
    return 0

def t409006100_x50():
    """State 0,5"""
    # talk:109120000:"Count Ymir..."
    # talk:109120001:"The stars...the sky... I see them not..."
    # talk:109121000:"The Night is ever-dark."
    # talk:109121001:"I need the stars... Give me light."
    assert t409006100_x35(flag7=2051459745, flag8=2051459746, text4=109120000, text5=109121000)
    """State 1"""
    # goods:2002120:Iris of Grace
    # goods:2002130:Iris of Occultation
    if (ComparePlayerInventoryNumber(ItemType.Goods, 2002120, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
        2002130, CompareType.GreaterOrEqual, 1, False)):
        """State 2,4"""
        assert t409006100_x51()
    else:
        """State 3"""
        pass
    """State 6"""
    return 0

def t409006100_x51():
    """State 0,11"""
    SetEventFlag(2051459730, FlagState.Off)
    """State 12"""
    SetEventFlag(2051459743, FlagState.Off)
    SetEventFlag(2051459744, FlagState.Off)
    SetEventFlag(2051459734, FlagState.Off)
    """State 1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # goods:2002120:Iris of Grace
    # action:24090002:"Use Iris of Grace"
    AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, 2002120, CompareType.GreaterOrEqual, 1, False),
                      1, 24090002, -1)
    # goods:2002130:Iris of Occultation
    # action:24090003:"Use Iris of Occultation"
    AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, 2002130, CompareType.GreaterOrEqual, 1, False),
                      2, 24090003, -1)
    # action:24090004:"Leave"
    AddTalkListData(3, 24090004, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,13"""
        SetEventFlag(2051452726, FlagState.On)
        """State 9"""
        SetEventFlag(2051459743, FlagState.On)
        """State 14"""
        Label('L0')
        def WhilePaused():
            GiveSpEffectToSelf(9625)
        assert t409006100_x52()
    elif GetTalkListEntryResult() == 2:
        """State 6,10"""
        SetEventFlag(2051459744, FlagState.On)
        Goto('L0')
    elif GetTalkListEntryResult() == 3:
        """State 7"""
        pass
    else:
        """State 8"""
        pass
    """State 15"""
    return 0

def t409006100_x52():
    """State 0,13"""
    if not GetEventFlag(2051459730):
        """State 14,21"""
        SetEventFlag(2051452720, FlagState.On)
        SetEventFlag(2051452723, FlagState.On)
        call = t409006100_x46(flag1=2051459727, flag2=2051459728, flag3=2051459729, z1=0)
        if call.Done():
            """State 22"""
            call = t409006100_x49()
            def ExitPause():
                SetEventFlag(2051452720, FlagState.Off)
                SetEventFlag(2051452723, FlagState.Off)
            if call.Done():
                Goto('L0')
            elif not GetEventFlag(2051452720) or not GetEventFlag(2051452723):
                pass
        elif not GetEventFlag(2051452720) or not GetEventFlag(2051452723):
            pass
        """State 1"""
    else:
        """State 15"""
        pass
    """State 2"""
    Label('L0')
    """State 3"""
    if not GetEventFlag(2051459730):
        """State 4"""
        pass
    else:
        """State 5,18"""
        SetEventFlag(2051459760, FlagState.On)
        """State 6"""
        if GetEventFlag(2051459743):
            """State 19"""
            # goods:2002120:Iris of Grace
            PlayerEquipmentQuantityChange(ItemType.Goods, 2002120, -1)
            """State 7"""
            assert GetCurrentStateElapsedTime() > 2
            """State 24"""
            SetUpdateDistance(100)
            # talk:109130000:"Oh, it blinds..."
            # talk:109130001:"As if our Night simply never was..."
            assert t409006100_x30(text6=109130000, mode3=1)
            """State 17"""
            SetEventFlag(2051459747, FlagState.On)
            """State 9"""
            assert GetEventFlag(2051459734)
            """State 11"""
            SetEventFlag(2051452726, FlagState.Off)
        else:
            """State 20"""
            # goods:2002130:Iris of Occultation
            PlayerEquipmentQuantityChange(ItemType.Goods, 2002130, -1)
            """State 8"""
            assert GetCurrentStateElapsedTime() > 2
            """State 23"""
            SetUpdateDistance(100)
            # talk:109131000:"No light...anywhere at all..."
            # talk:109131001:"This is the night I know. Our Night..."
            assert t409006100_x30(text6=109131000, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
            """State 16"""
            SetEventFlag(2051459748, FlagState.On)
            """State 10"""
            assert GetEventFlag(2051459734)
            """State 12"""
            SetEventFlag(2051459742, FlagState.On)
    """State 25"""
    return 0

