# -*- coding: utf-8 -*-
def t218001207_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t218001207_x4(flag1=3503, flag2=3501, flag3=3502, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1)
    Quit()

def t218001207_2000():
    """State 0,2,3"""
    assert t218001207_x33()
    """State 1"""
    EndMachine(2000)
    Quit()

def t218001207_x0(actionbutton1=_, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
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
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t218001207_x1():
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

def t218001207_x2(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t218001207_x18()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t218001207_x1()
    else:
        """State 4,7"""
        call = t218001207_x30()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t218001207_x1()
    """State 9"""
    return 0

def t218001207_x3():
    """State 0,1"""
    assert t218001207_x1()
    """State 2"""
    return 0

def t218001207_x4(flag1=3503, flag2=3501, flag3=3502, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                  flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                  mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t218001207_x21(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t218001207_x20()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t218001207_x5(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                  flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t218001207_x8(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t218001207_x12(val1=val1, z1=z1)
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
            call = t218001207_x14(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t218001207_x25() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t218001207_x10(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t218001207_x6(val2=10, val3=12):
    """State 0,1"""
    call = t218001207_x16(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t218001207_x2(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t218001207_x7(flag1=3503, val2=10, val3=12):
    """State 0,8"""
    assert t218001207_x32()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t218001207_x19()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t218001207_x1()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t218001207_x8(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t218001207_x9(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t218001207_x0(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t218001207_x9(machine1=_, val6=_):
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

def t218001207_x10(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t218001207_x1()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t218001207_x11()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t218001207_x26()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t218001207_x11():
    """State 0,1"""
    assert t218001207_x9(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t218001207_x12(val1=5, z1=1):
    """State 0,2"""
    assert t218001207_x22()
    """State 1"""
    call = t218001207_x13()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t218001207_x24()
    """State 4"""
    return 0

def t218001207_x13():
    """State 0,1"""
    assert t218001207_x9(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t218001207_x14(val5=12):
    """State 0,1"""
    call = t218001207_x15()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t218001207_x25()
    """State 3"""
    return 0

def t218001207_x15():
    """State 0,1"""
    assert t218001207_x9(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t218001207_x16(val2=10, val3=12):
    """State 0,5"""
    assert t218001207_x32()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t218001207_x17()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t218001207_x27()
    """Unused"""
    """State 6"""
    return 0

def t218001207_x17():
    """State 0,2"""
    call = t218001207_x9(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t218001207_x18():
    """State 0,1"""
    assert t218001207_x9(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t218001207_x19():
    """State 0,1"""
    assert t218001207_x9(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t218001207_x20():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t218001207_x21(flag1=3503, flag2=3501, flag3=3502, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t218001207_x5(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                             flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                             z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t218001207_x7(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t218001207_x6(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t218001207_x31() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t218001207_x22():
    """State 0,1"""
    assert t218001207_x23()
    """State 2"""
    return 0

def t218001207_x23():
    """State 0,1"""
    assert t218001207_x9(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t218001207_x24():
    """State 0,1"""
    call = t218001207_x9(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t218001207_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t218001207_x25():
    """State 0,1"""
    call = t218001207_x9(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t218001207_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t218001207_x26():
    """State 0,1"""
    call = t218001207_x9(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t218001207_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t218001207_x27():
    """State 0,1"""
    call = t218001207_x9(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t218001207_x3()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t218001207_x28(text1=_, mode3=1):
    """State 0,4"""
    assert t218001207_x29() and CheckSpecificPersonTalkHasEnded(0)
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

def t218001207_x29():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t218001207_x30():
    """State 0,1"""
    assert t218001207_x9(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t218001207_x31():
    """State 0,1"""
    assert t218001207_x1()
    """State 2"""
    return 0

def t218001207_x32():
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

def t218001207_x33():
    """State 0,1"""
    if GetEventFlag(3505):
        """State 3,7"""
        call = t218001207_x42()
        if call.Done():
            pass
        elif GetEventFlag(3506):
            """State 4"""
            Label('L0')
            """State 6"""
            call = t218001207_x34()
            if call.Done():
                pass
            elif GetEventFlag(3518):
                """State 2"""
                Label('L1')
                """State 5"""
                Quit()
    elif GetEventFlag(3506):
        Goto('L0')
    elif GetEventFlag(3518):
        Goto('L1')
    """State 8"""
    return 0

def t218001207_x34():
    """State 0"""
    while True:
        """State 1"""
        if (GetEventFlag(1044379255) and not GetEventFlag(1044379256) and not GetEventFlag(12079006) and not GetEventFlag(12079008)
            and not GetEventFlag(12029063) and not GetEventFlag(12029064)):
            """State 2"""
            assert t218001207_x35()
        elif not GetEventFlag(12029063) and GetEventFlag(12079005) and not GetEventFlag(12079006):
            """State 7"""
            assert t218001207_x36()
        elif GetEventFlag(12022710) and GetEventFlag(12029063) and not GetEventFlag(12029056):
            """State 3"""
            assert t218001207_x37()
        elif not GetEventFlag(12029064) and GetEventFlag(12079007) and not GetEventFlag(12079008):
            """State 4"""
            assert t218001207_x38()
        elif GetEventFlag(12022711) and not GetEventFlag(12029064) and not GetEventFlag(12029058):
            """State 5"""
            assert t218001207_x39()
        elif GetEventFlag(12029067) and not GetEventFlag(12029060):
            """State 8"""
            assert t218001207_x43()
        elif GetEventFlag(12029059) and not GetEventFlag(12029060):
            """State 9"""
            assert t218001207_x40()
        elif not GetEventFlag(12029065) and GetEventFlag(12029061) and not GetEventFlag(12029062):
            """State 6"""
            assert t218001207_x41()
    """Unused"""
    """State 10"""
    return 0

def t218001207_x35():
    """State 0,1"""
    SetEventFlag(1044379256, FlagState.On)
    """State 2"""
    # talk:21801000:"My lord host, do you hear that?"
    # talk:21801001:"The sound of water. The river that flows in my home, the Eternal City."
    # talk:21801002:"Good lord host, I beg you, we must see the Eternal City."
    # talk:21801003:"To discover the ancient wonders of the stars. A wellspring of strength."
    assert t218001207_x28(text1=21801000, mode3=1)
    """State 3"""
    return 0

def t218001207_x36():
    """State 0,1"""
    SetEventFlag(12079006, FlagState.On)
    """State 2"""
    # talk:21802000:"My lord host, great lord host."
    # talk:21802001:"May I ask something of you?"
    # talk:21802002:"A chalice is close by, the cradle of my kind..."
    # talk:21802003:"Would you mind finding it for me?"
    # talk:21802004:"Mm, you should find the chalice...and drink it dry."
    # talk:21802005:"Ahh, my lord host. I am terribly parched."
    # talk:21802006:"The chalice will quench my thirst, rejuvenate my flesh, and allow me to grant you further strength."
    # talk:21802007:"Please, my lord host. It is my only desire."
    assert t218001207_x28(text1=21802000, mode3=1)
    """State 3"""
    return 0

def t218001207_x37():
    """State 0,1"""
    SetEventFlag(12029056, FlagState.On)
    """State 2"""
    # talk:21802100:"Bless this brook of sustenance. My lord host..."
    assert t218001207_x28(text1=21802100, mode3=1)
    """State 3"""
    return 0

def t218001207_x38():
    """State 0,1"""
    SetEventFlag(12079008, FlagState.On)
    """State 2"""
    # talk:21803000:"My lord host, great lord host."
    # talk:21803001:"A tear chalice lies in these lands, too."
    # talk:21803002:"A tear chalice lies in these lands."
    # talk:21803003:"Our mother chalice."
    # talk:21803004:"Please, search out this most sacred chalice."
    # talk:21803005:"It's suffused with the blessed wonders of the stars..."
    assert t218001207_x28(text1=21803000, mode3=1)
    """State 3"""
    return 0

def t218001207_x39():
    """State 0,1"""
    SetEventFlag(12029058, FlagState.On)
    """State 2"""
    # talk:21804000:"Now, lord host."
    # talk:21804001:"Please, drink every last drop from the mother chalice."
    # talk:21804002:"So that we may form a perfect whole."
    assert t218001207_x28(text1=21804000, mode3=1)
    """State 3"""
    return 0

def t218001207_x40():
    """State 0,1"""
    SetEventFlag(12029060, FlagState.On)
    """State 2"""
    # talk:21805000:"Ahh, are you awake?"
    # talk:21805001:"We've become a perfect whole."
    # talk:21805002:"There is nothing to fear. I will merely follow in your footsteps."
    # talk:21805003:"Living only as you would have yourself."
    # talk:21805004:"And I vow, that when I perfect your form."
    assert t218001207_x28(text1=21805000, mode3=1)
    """State 3"""
    return 0

def t218001207_x41():
    """State 0,2"""
    SetEventFlag(12029065, FlagState.On)
    """State 1"""
    SetEventFlag(12029062, FlagState.On)
    """State 3"""
    # talk:21806000:"Ahh, how could you..."
    # talk:21806001:"I was you, and only you. We were one...together."
    # talk:21806002:"Please, I only want to live..."
    # talk:21806003:"I only wanted you..."
    # talk:21806004:"to become Lord..."
    # talk:21806005:"Gah..."
    assert t218001207_x28(text1=21806000, mode3=1)
    """State 4"""
    return 0

def t218001207_x42():
    """State 0,2"""
    # actionbutton:6000:"Talk"
    call = t218001207_x0(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000)
    if call.Done():
        pass
    elif GetEventFlag(1044382717):
        """State 1,3"""
        # actionbutton:6100:"Touch grace"
        assert (t218001207_x0(actionbutton1=6100, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=6000))
    """State 4"""
    return 0

def t218001207_x43():
    """State 0,1"""
    SetEventFlag(12029068, FlagState.On)
    """State 2"""
    # talk:21804100:"Oh no..."
    # talk:21804101:"Excuse me, lord host."
    # talk:21804102:"I'm still so very, very parched."
    # talk:21804103:"In the other Eternal City, there's a cradle chalice to be found."
    # talk:21804104:"And if you were to drink the entirety of that one, first..."
    assert t218001207_x28(text1=21804100, mode3=1)
    """State 3"""
    return 0

