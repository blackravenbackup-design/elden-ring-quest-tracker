# -*- coding: utf-8 -*-
def t416006100_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t416006100_x5(flag1=4403, flag2=4401, flag3=4402, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t416006100_1000():
    """State 0,2,3"""
    assert t416006100_x33()
    """State 1"""
    EndMachine(1000)
    Quit()

def t416006100_2000():
    """State 0,2,3"""
    assert t416006100_x34()
    """State 1"""
    EndMachine(2000)
    Quit()

def t416006100_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=_):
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
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t416006100_x1():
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

def t416006100_x2():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t416006100_x3(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t416006100_x19()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t416006100_x1()
    else:
        """State 4,7"""
        call = t416006100_x30()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t416006100_x1()
    """State 9"""
    return 0

def t416006100_x4():
    """State 0,1"""
    assert t416006100_x1()
    """State 2"""
    return 0

def t416006100_x5(flag1=4403, flag2=4401, flag3=4402, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t416006100_x22(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t416006100_x21()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t416006100_x6(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t416006100_x9(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t416006100_x13(val1=val1, z1=z1)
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
            call = t416006100_x15(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t416006100_x26() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t416006100_x11(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t416006100_x7(val2=10, val3=12):
    """State 0,1"""
    call = t416006100_x17(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t416006100_x3(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t416006100_x8(flag1=4403, val2=10, val3=12):
    """State 0,8"""
    assert t416006100_x32()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t416006100_x20()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t416006100_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t416006100_x9(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t416006100_x10(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t416006100_x0(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t416006100_x10(machine1=_, val6=_):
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

def t416006100_x11(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t416006100_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t416006100_x12()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t416006100_x27()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t416006100_x12():
    """State 0,1"""
    assert t416006100_x10(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t416006100_x13(val1=5, z1=1):
    """State 0,2"""
    assert t416006100_x23()
    """State 1"""
    call = t416006100_x14()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t416006100_x25()
    """State 4"""
    return 0

def t416006100_x14():
    """State 0,1"""
    assert t416006100_x10(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t416006100_x15(val5=12):
    """State 0,1"""
    call = t416006100_x16()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t416006100_x26()
    """State 3"""
    return 0

def t416006100_x16():
    """State 0,1"""
    assert t416006100_x10(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t416006100_x17(val2=10, val3=12):
    """State 0,5"""
    assert t416006100_x32()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t416006100_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t416006100_x28()
    """Unused"""
    """State 6"""
    return 0

def t416006100_x18():
    """State 0,2"""
    call = t416006100_x10(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t416006100_x19():
    """State 0,1"""
    assert t416006100_x10(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t416006100_x20():
    """State 0,1"""
    assert t416006100_x10(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t416006100_x21():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t416006100_x22(flag1=4403, flag2=4401, flag3=4402, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t416006100_x6(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t416006100_x8(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t416006100_x7(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t416006100_x31() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t416006100_x23():
    """State 0,1"""
    assert t416006100_x24()
    """State 2"""
    return 0

def t416006100_x24():
    """State 0,1"""
    assert t416006100_x10(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t416006100_x25():
    """State 0,1"""
    call = t416006100_x10(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t416006100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t416006100_x26():
    """State 0,1"""
    call = t416006100_x10(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t416006100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t416006100_x27():
    """State 0,1"""
    call = t416006100_x10(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t416006100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t416006100_x28():
    """State 0,1"""
    call = t416006100_x10(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t416006100_x4()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t416006100_x29(text1=_, flag9=_, mode3=1):
    """State 0,5"""
    assert t416006100_x2() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode3 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 6"""
    return 0

def t416006100_x30():
    """State 0,1"""
    assert t416006100_x10(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t416006100_x31():
    """State 0,1"""
    assert t416006100_x1()
    """State 2"""
    return 0

def t416006100_x32():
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

def t416006100_x33():
    """State 0,2"""
    call = t416006100_x35()
    if call.Done():
        pass
    elif GetEventFlag(2045422701):
        """State 1,3"""
        assert t416006100_x2()
    """State 4"""
    return 0

def t416006100_x34():
    """State 0,1"""
    if not GetEventFlag(4899):
        """State 2"""
        while True:
            """State 8"""
            # actionbutton:6000:"Talk"
            call = t416006100_x0(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                                 flag4=2045422701)
            if call.Done():
                break
            elif (not GetEventFlag(2045422700) and GetRelativeAngleBetweenSelfAndPlayer() < 90 and GetRelativeAngleBetweenPlayerAndSelf()
                  < 90 and GetDistanceToPlayer() < 2.5 and GetEventFlag(4405)):
                """State 4,6"""
                SetEventFlag(2045422700, FlagState.On)
            elif (GetEventFlag(2045422700) and (GetRelativeAngleBetweenSelfAndPlayer() >= 90 or GetRelativeAngleBetweenPlayerAndSelf()
                  >= 90 or GetDistanceToPlayer() > 2.5)):
                """State 5,7"""
                SetEventFlag(2045422700, FlagState.Off)
    else:
        """State 3"""
        pass
    """State 9"""
    return 0

def t416006100_x35():
    """State 0,1"""
    if not GetEventFlag(4899):
        """State 2,4"""
        if not GetEventFlag(4927):
            """State 5,8"""
            def WhilePaused():
                RequestAnimation(90300, -1)
            assert t416006100_x37()
        else:
            """State 6,9"""
            def WhilePaused():
                RequestAnimation(90300, -1)
            assert t416006100_x36()
        """State 7"""
        SetEventFlag(2045429227, FlagState.On)
    else:
        """State 3"""
        pass
    """State 10"""
    return 0

def t416006100_x36():
    """State 0,1"""
    if not GetEventFlag(2045429227):
        """State 2,11"""
        # talk:116065000:"You must be the Tarnished."
        # talk:116065001:"I am Ansbach. Formerly in service to Lord Mohg."
        # talk:116065002:"But now, like you, another soul guided by Kindly Miquella."
        # talk:116065003:"I'm hardly the steady hand I once was. My fighting days are far behind me."
        assert t416006100_x29(text1=116065000, flag9=2045429214, mode3=1)
    else:
        """State 8,7"""
        if GetEventFlag(2045429214) and not GetEventFlag(2045429221):
            """State 9,14"""
            # talk:116066000:"Yes, I am well aware."
            # talk:116066001:"Kindly Miquella has discarded his Great Rune."
            # talk:116066002:"The fog that vexed my aging faculties has been lifted."
            # talk:116066003:"And follies better left forgotten haunt me once again."
            # talk:116066004:"..."
            # talk:116066005:"Once, in an attempt to free Lord Mohg from his enchantment,"
            # talk:116066006:"I challenged Tender Miquella, only to have my own heart rather artfully stolen."
            # talk:116066007:"I knew not how weak I was."
            # talk:116066008:"I believed that with sufficient mastery, even an Empyrean would be within reach of my blade."
            # talk:116066009:"I could not have been more mistaken..."
            # talk:116066010:"Miquella the Kind...is a monster."
            # talk:116066011:"Pure and radiant, he wields love to shrive clean the hearts of men."
            # talk:116066012:"There is nothing more terrifying."
            assert t416006100_x29(text1=116066000, flag9=2045429221, mode3=1)
        else:
            """State 10,4"""
            if not GetEventFlag(2045429214) and not GetEventFlag(2045429213):
                """State 5,12"""
                # talk:116060000:"Kindly Miquella has discarded his Great Rune."
                # talk:116060001:"The fog that vexed my aging faculties has been lifted."
                # talk:116060002:"And follies better left forgotten haunt me once again."
                # talk:116060003:"..."
                # talk:116060004:"Once, in an attempt to free Lord Mohg from his enchantment,"
                # talk:116060005:"I challenged Tender Miquella, only to have my own heart rather artfully stolen."
                # talk:116060006:"I knew not how weak I was."
                # talk:116060007:"I believed that with sufficient mastery, even an Empyrean would be within reach of my blade."
                # talk:116060008:"I could not have been more mistaken..."
                # talk:116060009:"Miquella the Kind...is a monster."
                # talk:116060010:"Pure and radiant, he wields love to shrive clean the hearts of men."
                # talk:116060011:"There is nothing more terrifying."
                assert t416006100_x29(text1=116060000, flag9=2045429213, mode3=1)
            else:
                """State 6,13"""
                # talk:116061000:"Righteous Tarnished. Miquella the Kind makes my blood run cold."
                # talk:116061001:"I am loath to admit it, but even at this very instant I wish to run very far away indeed."
                assert t416006100_x29(text1=116061000, flag9=2045429215, mode3=1)
                Goto('L0')
        """State 3"""
        SetEventFlag(2045429225, FlagState.On)
    """State 15"""
    Label('L0')
    return 0

def t416006100_x37():
    """State 0,1"""
    if not GetEventFlag(2045429206):
        """State 3,10"""
        # talk:116010000:"You must be the Tarnished."
        # talk:116010001:"I am Ansbach. Formerly in service to Lord Mohg."
        # talk:116010002:"But now, like you, another soul guided by Kindly Miquella."
        # talk:116010003:"I'm hardly the steady hand I once was. My fighting days are far behind me."
        # talk:116010004:"Which is why I have chosen to dedicate myself to investigation."
        # talk:116010005:"To discern Tender Miquella's ultimate purpose."
        # talk:116010006:"I'd rather not volunteer service to a new master unless I know that I can be of use."
        assert t416006100_x29(text1=116010000, flag9=2045429206, mode3=1)
    else:
        """State 4,2"""
        if not GetEventFlag(2045429207):
            """State 5,11"""
            # talk:116020000:"May I request a service of you?"
            # talk:116020001:"Six crosses, identical to this one, have been discovered in these lands."
            # talk:116020002:"They are akin to Tender Miquella's footprints. Or gravestones, which mark what he's left behind."
            # talk:116020003:"If you discover any more crosses,"
            # talk:116020004:"be certain to tell me."
            # talk:116020005:"I presume you, too, are keen to know."
            # talk:116020006:"Just what Kind Miquella is doing here."
            assert t416006100_x29(text1=116020000, flag9=2045429207, mode3=1)
        else:
            """State 6,7"""
            if not GetEventFlag(2045429205):
                """State 8,13"""
                # talk:116021000:"If you discover any more crosses,"
                # talk:116021001:"be certain to tell me."
                # talk:116021002:"I presume you, too, are keen to know."
                # talk:116021003:"Just what Kind Miquella is doing here."
                assert t416006100_x29(text1=116021000, flag9=2045429208, mode3=1)
            else:
                """State 9,12"""
                assert t416006100_x38()
    """State 14"""
    return 0

def t416006100_x38():
    """State 0,1"""
    if not GetEventFlag(2045429209) or not GetEventFlag(2045429210):
        """State 2,22"""
        Label('L0')
        # talk:116022000:"Righteous Tarnished. What brings you here?"
        assert t416006100_x29(text1=116022000, flag9=2045429216, mode3=1)
        """State 16"""
        if not GetEventFlag(2045429220):
            """State 17"""
            pass
        else:
            """State 18,3"""
            if GetEventFlag(4910) or GetEventFlag(4911) or GetEventFlag(4915):
                """State 5,4"""
                if GetEventFlag(4910) and not GetEventFlag(2045429209):
                    """State 6"""
                    pass
                else:
                    """State 7,8"""
                    if GetEventFlag(4911) and not GetEventFlag(2045429210):
                        """State 9"""
                        pass
                    else:
                        """State 10,19"""
                        if GetEventFlag(4915) and not GetEventFlag(2045429222):
                            """State 20"""
                            pass
                        else:
                            """State 21"""
                            Goto('L1')
            else:
                """State 11"""
                Goto('L1')
        """State 23"""
        assert t416006100_x39()
    else:
        """State 12,13"""
        if not GetEventFlag(2045429211):
            """State 14,24"""
            # talk:116050000:"Righteous Tarnished. I have reasoned through my findings."
            # talk:116050001:"Concerning Kind Miquella's intentions—why he is here."
            # talk:116050002:"The full picture is yet to coalesce,"
            # talk:116050003:"but we do know that he is bound for the tower of shadow."
            # talk:116050004:"And that is where he intends to rise to true godhood..."
            # talk:116050005:"The tower of shadow houses a divine gateway."
            # talk:116050006:"A well-kept secret, it was, but..."
            # talk:116050007:"The gateway was once the birthplace of a god."
            # talk:116050008:"A god we know all too well."
            assert t416006100_x29(text1=116050000, flag9=2045429211, mode3=1)
        else:
            """State 15"""
            Goto('L0')
    """State 25"""
    Label('L1')
    return 0

def t416006100_x39():
    """State 0,13"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 17"""
    # action:24160007:"Ask about the person in verdigris armor"
    AddTalkListDataIf(not GetEventFlag(2045429220), 1, 24160007, -1)
    """State 4"""
    if not GetEventFlag(2045429209) and GetEventFlag(4910):
        """State 5,14"""
        # action:24160000:"Speak of the cross at the tower"
        AddTalkListData(2, 24160000, -1)
    else:
        """State 6"""
        pass
    """State 7"""
    if not GetEventFlag(2045429210) and GetEventFlag(4911):
        """State 8,15"""
        # action:24160001:"Speak of the cross where the eye was abandoned"
        AddTalkListData(3, 24160001, -1)
    else:
        """State 9"""
        pass
    """State 18"""
    if not GetEventFlag(2045429222) and GetEventFlag(4915):
        """State 19,21"""
        # action:24160012:"Speak of the cross at the coast"
        AddTalkListData(4, 24160012, -1)
    else:
        """State 20"""
        pass
    """State 1"""
    # action:24160002:"Leave"
    AddTalkListData(5, 24160002, -1)
    """State 2"""
    OpenConversationChoicesMenu(0)
    """State 3"""
    if GetTalkListEntryResult() == 1:
        """State 16,25"""
        # talk:116025000:"Oh, you must mean Sir Moore."
        # talk:116025001:"Sir Moore is a kind and stalwart ally."
        # talk:116025002:"He provisions our little outfit."
        # talk:116025003:"Sir Moore traffics with the forager brood."
        # talk:116025004:"His brethren who collect supplies from all corners of the land."
        # talk:116025005:"No doubt they find inspiration in his many virtues."
        # talk:116025006:"These are not your foes, Tarnished."
        # talk:116025007:"Should you spot any forager brood, be sure to mind your manners."
        assert t416006100_x29(text1=116025000, flag9=2045429220, mode3=1)
    elif GetTalkListEntryResult() == 2:
        """State 10,23"""
        # talk:116030000:"Well, I am much obliged."
        # talk:116030001:"As suspected, Kindly Miquella has visited the lands which hold the tower."
        # talk:116030002:"And appears intent on wholly dispossessing himself of his flesh."
        # talk:116030003:"He must be seeking entrance to the tower of shadow."
        assert t416006100_x29(text1=116030000, flag9=2045429209, mode3=1)
    elif GetTalkListEntryResult() == 3:
        """State 11,24"""
        # talk:116040000:"Well, I am much obliged."
        # talk:116040001:"I can hardly believe it, he's divested himself of his very eye..."
        # talk:116040002:"Tender Miquella's eye is no mere morsel of flesh."
        # talk:116040003:"It is a vessel of soaring grace. Proof of his Empyrean lineage."
        # talk:116040004:"I wonder, does Miquella the Kind intend to sever his very birthright?"
        # talk:116040005:"His fate as a child of the Erdtree?"
        assert t416006100_x29(text1=116040000, flag9=2045429210, mode3=1)
    elif GetTalkListEntryResult() == 4:
        """State 22,26"""
        # talk:116045000:"Well, I am much obliged."
        # talk:116045001:"To think there was a cross left in such a faraway place..."
        # talk:116045002:"And that deep-purple water lilies would be blooming there."
        # talk:116045003:"This can only mean Kindly Miquella has divested himself even of that..."
        # talk:116045004:"His adoring other self, his blossom of slumber."
        assert t416006100_x29(text1=116045000, flag9=2045429222, mode3=1)
    elif GetTalkListEntryResult() == 5 or GetTalkListEntryResult() == 0:
        """State 12"""
        pass
    """State 27"""
    return 0

