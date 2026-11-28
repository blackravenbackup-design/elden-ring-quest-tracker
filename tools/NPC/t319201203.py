# -*- coding: utf-8 -*-
def t319201203_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t319201203_x14(flag1=4063, flag2=4061, flag3=4062, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    Quit()

def t319201203_1000():
    """State 0,2,3"""
    assert t319201203_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t319201203_1001():
    """State 0,2,3"""
    assert t319201203_x1()
    """State 1"""
    EndMachine(1001)
    Quit()

def t319201203_1101():
    """State 0,2,3"""
    assert t319201203_x2()
    """State 1"""
    EndMachine(1101)
    Quit()

def t319201203_1102():
    """State 0,2,3"""
    t319201203_x3()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t319201203_1103():
    """State 0,2,3"""
    assert t319201203_x4()
    """State 1"""
    EndMachine(1103)
    Quit()

def t319201203_2000():
    """State 0,2,3"""
    assert t319201203_x5(z5=10, z6=12)
    """State 1"""
    EndMachine(2000)
    Quit()

def t319201203_x0():
    """State 0,1"""
    if GetEventFlag(4066):
        """State 3"""
        assert t319201203_x6()
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t319201203_x1():
    """State 0,1"""
    # talk:31981200:"You defiled cretin. My brother is now avenged!"
    t319201203_x41(text1=31981200, mode3=1)
    Quit()
    """Unused"""
    """State 2"""
    return 0

def t319201203_x2():
    """State 0,3,4"""
    if not GetEventFlag(12032700):
        """State 1,6"""
        # talk:31981000:"Oof!"
        assert t319201203_x40(text2=31981000, flag9=12032700, mode4=1)
    elif not GetEventFlag(12032701):
        """State 2,7"""
        # talk:31981010:"What's the meaning of this?"
        # talk:31981011:"Has she bewitched you?"
        assert t319201203_x40(text2=31981010, flag9=12032701, mode4=1)
    else:
        """State 5"""
        pass
    """State 8"""
    return 0

def t319201203_x3():
    """State 0,2,3,4"""
    assert t319201203_x7()
    """State 1"""
    Quit()
    """Unused"""
    """State 5"""
    return 0

def t319201203_x4():
    """State 0,1"""
    # talk:31981300:"How could this..."
    # talk:31981301:"Forgive me, Darian... D-Darian..."
    t319201203_x41(text1=31981300, mode3=1)
    Quit()
    """Unused"""
    """State 2"""
    return 0

def t319201203_x5(z5=10, z6=12):
    """State 0,2"""
    if GetEventFlag(4066):
        """State 3,5"""
        assert t319201203_x8(z7=10, z8=12)
    else:
        """State 1,4"""
        # actionbutton:6000:"Talk"
        assert (t319201203_x9(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                flag4=6000))
    """State 6"""
    return 0

def t319201203_x6():
    """State 0,1"""
    if GetEventFlag(12039005):
        """State 3"""
        # talk:31902200:"Darian, now I have no regrets."
        # talk:31902201:"Honeyed rays of gold, deliver my spirit."
        assert t319201203_x39(text3=31902200, mode5=1)
    else:
        """State 2"""
        # talk:31902100:"Ah. Hello."
        # talk:31902101:"The rotten witch is dead. The Golden Order, unsullied."
        # talk:31902102:"Now I can look my brother Darian in the eye."
        # talk:31902103:"Honeyed rays of gold, deliver my spirit."
        assert t319201203_x38(text4=31902100, flag10=12039005, mode6=1)
    """State 4"""
    return 0

def t319201203_x7():
    """State 0,2"""
    if not GetEventFlag(12039002):
        """State 3,5"""
        # talk:31981100:"Very well."
        # talk:31981101:"Then you are a blight."
        # talk:31981102:"A defiler of the Golden Order, and murderer of my brother!"
        # talk:31981103:"Die! Die! Die!"
        # talk:31981104:"I'll grind your corpse into that vile wench's rotting remains."
        # talk:31981105:"A witch's eternal embrace, just as you wished!"
        assert t319201203_x40(text2=31981100, flag9=12039002, mode4=1)
    else:
        """State 4"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 6"""
    return 0

def t319201203_x8(z7=10, z8=12):
    """State 0"""
    while True:
        """State 1"""
        # actionbutton:6000:"Talk"
        call = t319201203_x9(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                             flag4=6000)
        if call.Done():
            break
        elif not GetEventFlag(12039011) and GetDistanceToPlayer() < 80:
            """State 2"""
            # talk:31902000:"Ha! Prince of Death, take a good long look!"
            # talk:31902001:"See the wrath of the Golden Order! The Order's justice, writ in blood!"
            # talk:31902002:"This is what's become of your precious witch! Naught but expired meat and bone!"
            # talk:31902003:"This is a proper death, O Prince!"
            # talk:31902004:"Look at this rotten whore. No more children can be got from this useless flesh!"
            # talk:31902005:"Behold, your mother is dead!"
            # talk:31902006:"Heh heh heh heh..."
            # talk:31902007:"This is revenge, you witch! And you, you ghoul! This is the wrath of D!"
            assert t319201203_x40(text2=31902000, flag9=12039011, mode4=1)
            """State 3"""
            # actionbutton:6000:"Talk"
            call = t319201203_x9(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                                 flag4=6000)
            def WhilePaused():
                GiveSpEffectToSelfIf(not CheckSpecificPersonTalkHasEnded(0), 9625)
            if call.Done():
                break
            elif GetPlayerYDistance() > 90:
                """State 4"""
                assert t319201203_x10()
    """State 5"""
    return 0

def t319201203_x9(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag5) or GetEventFlag(flag11) or GetEventFlag(flag12) or GetEventFlag(flag13) or
                GetEventFlag(flag14))
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag11) and not GetEventFlag(flag12)
            and not GetEventFlag(flag13) and not GetEventFlag(flag14))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t319201203_x10():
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

def t319201203_x11():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t319201203_x12(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t319201203_x28()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t319201203_x10()
    else:
        """State 4,7"""
        call = t319201203_x43()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t319201203_x10()
    """State 9"""
    return 0

def t319201203_x13():
    """State 0,1"""
    assert t319201203_x10()
    """State 2"""
    return 0

def t319201203_x14(flag1=4063, flag2=4061, flag3=4062, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t319201203_x31(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t319201203_x30()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t319201203_x15(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t319201203_x18(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t319201203_x22(val1=val1, z1=z1)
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
            call = t319201203_x24(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t319201203_x35() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t319201203_x20(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t319201203_x16(val2=10, val3=12):
    """State 0,1"""
    call = t319201203_x26(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t319201203_x12(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t319201203_x17(flag1=4063, val2=10, val3=12):
    """State 0,8"""
    assert t319201203_x45()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t319201203_x29()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t319201203_x10()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t319201203_x18(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t319201203_x19(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t319201203_x9(actionbutton1=actionbutton1, flag5=flag5, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t319201203_x19(machine1=_, val6=_):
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

def t319201203_x20(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t319201203_x10()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t319201203_x21()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t319201203_x36()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t319201203_x21():
    """State 0,1"""
    assert t319201203_x19(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t319201203_x22(val1=5, z1=1):
    """State 0,2"""
    assert t319201203_x32()
    """State 1"""
    call = t319201203_x23()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t319201203_x34()
    """State 4"""
    return 0

def t319201203_x23():
    """State 0,1"""
    assert t319201203_x19(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t319201203_x24(val5=12):
    """State 0,1"""
    call = t319201203_x25()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t319201203_x35()
    """State 3"""
    return 0

def t319201203_x25():
    """State 0,1"""
    assert t319201203_x19(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t319201203_x26(val2=10, val3=12):
    """State 0,5"""
    assert t319201203_x45()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t319201203_x27()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t319201203_x37()
    """Unused"""
    """State 6"""
    return 0

def t319201203_x27():
    """State 0,2"""
    call = t319201203_x19(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t319201203_x28():
    """State 0,1"""
    assert t319201203_x19(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t319201203_x29():
    """State 0,1"""
    assert t319201203_x19(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t319201203_x30():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t319201203_x31(flag1=4063, flag2=4061, flag3=4062, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t319201203_x15(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t319201203_x17(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t319201203_x16(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t319201203_x44() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t319201203_x32():
    """State 0,1"""
    assert t319201203_x33()
    """State 2"""
    return 0

def t319201203_x33():
    """State 0,1"""
    assert t319201203_x19(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t319201203_x34():
    """State 0,1"""
    call = t319201203_x19(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t319201203_x13()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t319201203_x35():
    """State 0,1"""
    call = t319201203_x19(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t319201203_x13()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t319201203_x36():
    """State 0,1"""
    call = t319201203_x19(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t319201203_x13()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t319201203_x37():
    """State 0,1"""
    call = t319201203_x19(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t319201203_x13()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t319201203_x38(text4=31902100, flag10=12039005, mode6=1):
    """State 0,5"""
    assert t319201203_x11() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:31902100:"Ah. Hello."
    # talk:31902101:"The rotten witch is dead. The Golden Order, unsullied."
    # talk:31902102:"Now I can look my brother Darian in the eye."
    # talk:31902103:"Honeyed rays of gold, deliver my spirit."
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag10, FlagState.On)
    """State 6"""
    return 0

def t319201203_x39(text3=31902200, mode5=1):
    """State 0,4"""
    assert t319201203_x11() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:31902200:"Darian, now I have no regrets."
    # talk:31902201:"Honeyed rays of gold, deliver my spirit."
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

def t319201203_x40(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t319201203_x42() and CheckSpecificPersonTalkHasEnded(0)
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

def t319201203_x41(text1=_, mode3=1):
    """State 0,4"""
    assert t319201203_x42() and CheckSpecificPersonTalkHasEnded(0)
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

def t319201203_x42():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t319201203_x43():
    """State 0,1"""
    assert t319201203_x19(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t319201203_x44():
    """State 0,1"""
    assert t319201203_x10()
    """State 2"""
    return 0

def t319201203_x45():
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

