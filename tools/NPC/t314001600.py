# -*- coding: utf-8 -*-
def t314001600_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t314001600_x19(flag1=3443, flag2=3441, flag3=3442, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    def WhilePaused():
        GiveSpEffectToSelfIf(GetEventFlag(3449), 9620)
    Quit()

def t314001600_1000():
    """State 0,2,3"""
    assert t314001600_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t314001600_2000():
    """State 0,2,3"""
    assert t314001600_x8()
    """State 1"""
    EndMachine(2000)
    Quit()

def t314001600_x0():
    """State 0,1"""
    if GetEventFlag(3445):
        """State 3"""
        assert t314001600_x1()
    elif GetEventFlag(3446):
        """State 4"""
        assert t314001600_x2()
    elif GetEventFlag(3447):
        """State 5"""
        assert t314001600_x3()
    elif GetEventFlag(3448):
        """State 6"""
        assert t314001600_x4()
    elif GetEventFlag(3449):
        """State 7"""
        assert t314001600_x5()
    elif GetEventFlag(3450):
        """State 8"""
        assert t314001600_x6()
    elif GetEventFlag(3451):
        """State 9"""
        def WhilePaused():
            RequestAnimation(90315, -1)
        assert t314001600_x7()
    else:
        """State 2"""
        pass
    """State 10"""
    return 0

def t314001600_x1():
    """State 0,1"""
    if not GetEventFlag(11109406):
        """State 2,5"""
        # talk:31400100:"Ah, hello. You must be new here."
        # talk:31400101:"I'm..."
        # talk:31400102:"Well, just call me Diallos."
        # talk:31400103:"The honor of one's house holds little import in these lands."
        # talk:31400104:"By the way, have you met a young woman named Lanya on your travels?"
        # talk:31400105:"She's my servant, but fickle as the wind."
        # talk:31400106:"Take your eyes off her for but a moment and she's good as gone."
        # talk:31400107:"If you find her, please be sure to tell me."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t314001600_x43(text2=31400100, mode4=1)
        """State 4"""
        SetEventFlag(11109406, FlagState.On)
    else:
        """State 3,6"""
        # talk:31400200:"Be sure to tell me if you meet a young woman named Lanya."
        # talk:31400201:"She's a servant to my house."
        # talk:31400202:"She's been my companion since childhood."
        # talk:31400203:"I've lost count of the number of times I've had to find her like this."
        # talk:31400204:"Honestly, she's such a little tomboy."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t314001600_x43(text2=31400200, mode4=1)
    """State 7"""
    return 0

def t314001600_x2():
    """State 0,1"""
    if GetEventFlag(1037449205):
        """State 2,6"""
        # talk:31401400:"They laid hands upon my servant Lanya,\nand I refuse to let the insult stand."
        # talk:31401401:""The tale of House Hoslow is told in blood.""
        # talk:31401402:"I, Diallos, swear to deliver the message."
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t314001600_x43(text2=31401400, mode4=1)
    elif GetEventFlag(11109406):
        """State 3,7"""
        # talk:31401100:"Hello, friend. Tell me if you know, would you."
        # talk:31401101:"The whereabouts of the hidden house of those despicable fiends.\nThe recusants who hunt their fellow Tarnished."
        # talk:31401102:"They laid hands upon my servant Lanya,\nand I refuse to let the insult stand."
        # talk:31401103:""The tale of House Hoslow is told in blood.""
        # talk:31401104:"I, Diallos, swear to deliver the message."
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t314001600_x43(text2=31401100, mode4=1)
        """State 5"""
        Label('L0')
        SetEventFlag(1037449205, FlagState.On)
    else:
        """State 4,8"""
        # talk:31401300:"Who on earth are you?"
        # talk:31401301:"Hmph, never mind. But tell me if you know, would you."
        # talk:31401302:"The whereabouts of the hidden house of those despicable fiends.\nThe recusants who hunt their fellow Tarnished."
        # talk:31401303:"They laid hands upon my servant Lanya,\nand I refuse to let the insult stand."
        # talk:31401304:""The tale of House Hoslow is told in blood.""
        # talk:31401305:"I, Diallos, swear to deliver the message."
        def WhilePaused():
            RequestAnimation(90305, -1)
        assert t314001600_x43(text2=31401300, mode4=1)
        Goto('L0')
    """State 9"""
    return 0

def t314001600_x3():
    """State 0,1"""
    if not GetEventFlag(11109430):
        """State 2,5"""
        # talk:31401200:"Ah, you again, is it?"
        # talk:31401201:"The recusants sent a lackey."
        # talk:31401202:"Can you believe they invited me to join them?\nNow! After what they did..."
        # talk:31401203:"I can scarcely believe it myself. Do they think me a fool?"
        # talk:31401204:"You might be surprised to learn I took them up on the offer."
        # talk:31401205:"Then I only had to ask. The location of the recusant hideout."
        # talk:31401206:"It's on Mt. Gelmir, found off the old road that leads west\nfrom the town of windmills."
        # talk:31401207:"That's where they hide. The manor on the peak."
        # talk:31401208:"Just you wait, wretched recusants."
        # talk:31401209:"You'll rue the day you insulted my name by laying hands on Lanya."
        # talk:31401210:""The tale of House Hoslow is told in blood" after all."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t314001600_x43(text2=31401200, mode4=1)
    else:
        """State 3,6"""
        # talk:31401500:"It's on Mt. Gelmir, found off the old road that leads west\nfrom the town of windmills."
        # talk:31401501:"That's where they hide. The manor on the peak."
        # talk:31401502:"Just you wait, wretched recusants."
        # talk:31401503:""The tale of House Hoslow is told in blood" after all."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t314001600_x43(text2=31401500, mode4=1)
    """State 4"""
    SetEventFlag(11109430, FlagState.On)
    """State 7"""
    return 0

def t314001600_x4():
    """State 0,1"""
    if not GetEventFlag(16009405):
        """State 2,7"""
        # talk:31402000:"Ah. Oh... I-it's you, is it?"
        # talk:31402001:"Well. Nice to see you again."
        # talk:31402002:"So you've been invited as well, I see."
        # talk:31402003:"Then we're comrades in arms, henceforth.\nYou watch my back, and I'll watch yours, yes?"
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t314001600_x43(text2=31402000, mode4=1)
        """State 5"""
        SetEventFlag(16009405, FlagState.On)
    elif not GetEventFlag(16009406):
        """State 4,8"""
        # talk:31402100:"I, um, I can tell... You're wondering about Lanya..."
        # talk:31402101:"Well, you see, I..."
        # talk:31402102:"After much internal debate, I've come to realise..."
        # talk:31402103:"Revenge is not the answer."
        # talk:31402104:"According to Lady Tanith..."
        # talk:31402105:"I've got the stuff of champions."
        # talk:31402106:"And champions, ironic as it is, are oft forced to walk a tainted path."
        # talk:31402107:"It hit me like a bolt from the blue..."
        # talk:31402108:"That my former thoughts were simple naiveté."
        # talk:31402109:"Of course, my heart weeps for Lanya."
        # talk:31402110:"That unfortunate incident was a cruel twist of fate indeed."
        # talk:31402111:"But succumbing to the pain and sadness caused won't\nmake me a champion, will it."
        # talk:31402112:"Lanya knows this, I'm certain. Fate has laid hard roads for us both."
        # talk:31402113:"But such is true of any road trod by champions."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t314001600_x43(text2=31402100, mode4=1)
        """State 6"""
        SetEventFlag(16009406, FlagState.On)
    else:
        """State 3,9"""
        # talk:31402200:"I always resented these hands."
        # talk:31402201:"Their pale complexion, a far cry from any warrior's. The shame of House Hoslow."
        # talk:31402202:"But that won't be the case for long."
        # talk:31402203:"They'll be darkened by grit, once I've set out on the path of champions."
        # talk:31402204:""The tale of House Hoslow is told in blood" after all."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t314001600_x43(text2=31402200, mode4=1)
    """State 10"""
    return 0

def t314001600_x5():
    """State 0,1"""
    if not GetEventFlag(16009415):
        """State 2,6"""
        # talk:31403000:"Ah, it's you, is it."
        # talk:31403001:"I'm terribly sorry, but would you mind giving me some time to myself?"
        # talk:31403002:"I haven't achieved anything at all thus far."
        # talk:31403003:"Even though I've dirtied my hands time and time again."
        # talk:31403004:"I'm still yet to achieve anything."
        # talk:31403005:"Perhaps I am a fool after all..."
        # talk:31403006:"No. It's worse than that. As things stand I've given up on the\npath of revenge and sullied the name of my house."
        # talk:31403007:"What an easy mark I must have been..."
        # talk:31403008:"How did it take me so long to realise, honestly..."
        # talk:31403009:"There's just no end to my foolishness, is there..."
        assert t314001600_x43(text2=31403000, mode4=1)
        """State 4"""
        SetEventFlag(16009415, FlagState.On)
    else:
        """State 3,7"""
        # talk:31403200:"Perhaps I am a fool after all..."
        # talk:31403201:"No. It's worse than that. As things stand I've given up on the\npath of revenge and sullied the name of my house."
        # talk:31403202:"What an easy mark I must have been..."
        assert t314001600_x43(text2=31403200, mode4=1)
    """State 5"""
    SetEventFlag(16002730, FlagState.On)
    """State 8"""
    return 0

def t314001600_x6():
    """State 0,4"""
    if not GetEventFlag(1039449305):
        """State 1,5"""
        # talk:31404100:"Oh? My friend, it's been far too long."
        # talk:31404101:"I have to say you caught me at a rather low point."
        # talk:31404102:"But...as you see, I've put all that behind me."
        # talk:31404103:"Left the Volcano Manor. Forging my own path now.\nMaking my own choices."
        # talk:31404104:"Even a fool like me can look after some simple jars."
        # talk:31404105:"Do you pity me? Well don't. I feel like for the first time\nin my life I'm on the straight and narrow."
        assert t314001600_x43(text2=31404100, mode4=1)
        """State 3"""
        SetEventFlag(1039449305, FlagState.On)
    else:
        """State 2,6"""
        # talk:31404200:"A fool I may be, but I can look after some simple jars."
        # talk:31404201:"Do you pity me? Well don't. I feel like for the first time\nin my life I'm on the straight and narrow."
        assert t314001600_x43(text2=31404200, mode4=1)
    """State 7"""
    return 0

def t314001600_x7():
    """State 0,1"""
    assert t314001600_x9()
    """State 2"""
    return 0

def t314001600_x8():
    """State 0,1"""
    if GetEventFlag(3446):
        """State 2,8"""
        assert t314001600_x10(val7=10, z8=12)
    elif GetEventFlag(3449):
        """State 3,9"""
        assert t314001600_x11(val6=10, z7=12)
    elif GetEventFlag(3450):
        """State 4,10"""
        assert t314001600_x12(z5=10, z6=12)
    elif GetEventFlag(3451):
        """State 6,11"""
        assert t314001600_x13()
    else:
        """State 5,7"""
        # actionbutton:6000:"Talk"
        assert (t314001600_x14(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                flag4=6000))
    """State 12"""
    return 0

def t314001600_x9():
    """State 0,9"""
    # talk:31405100:"...Ah, you..."
    # talk:31405101:"Are the jars...they alright?"
    # talk:31405102:"Did I defend them?"
    assert t314001600_x43(text2=31405100, mode4=1)
    """State 1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 3"""
    # action:23141000:"You defended them"
    AddTalkListData(1, 23141000, -1)
    # action:23141001:"I'm afraid not"
    AddTalkListData(2, 23141001, -1)
    """State 2"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,10"""
        # talk:31405200:"Then all is well..."
        # talk:31405201:"This fool proved his worth, in the end..."
        assert t314001600_x43(text2=31405200, mode4=1)
        """State 8"""
        Label('L0')
        SetEventFlag(1039449315, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 6,11"""
        # talk:31405300:"Ha...ha ha..."
        # talk:31405301:"I see... I see..."
        # talk:31405302:"I've been a fool...to the last..."
        assert t314001600_x43(text2=31405300, mode4=1)
        Goto('L0')
    else:
        """State 7"""
        pass
    """State 12"""
    return 0

def t314001600_x10(val7=10, z8=12):
    """State 0"""
    while True:
        """State 4"""
        # actionbutton:6000:"Talk"
        call = t314001600_x14(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                              flag4=6000)
        if call.Done():
            break
        elif GetDistanceToPlayer() < val7 and not GetEventFlag(1037442700):
            pass
        """State 1,2"""
        SetEventFlag(1037442700, FlagState.On)
        """State 5"""
        # talk:31401000:"Lanya... Lanya..."
        # talk:31401001:"It's me, Diallos. Answer me, would you?"
        call = t314001600_x44(text1=31401000, mode3=1)
        if call.Done():
            pass
        elif GetEventFlag(1037449205):
            """State 3"""
            pass
    """State 6"""
    return 0

def t314001600_x11(val6=10, z7=12):
    """State 0"""
    while True:
        """State 4"""
        # actionbutton:6000:"Talk"
        call = t314001600_x14(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                              flag4=6000)
        if call.Done():
            break
        elif ((GetDistanceToPlayer() < val6 and GetEventFlag(16009415) and not GetEventFlag(16002730) and not GetEventFlag(16009416)
              and GetEventFlagValue(16009260, 4) > 2) or (GetDistanceToPlayer() < val6 and not GetEventFlag(16009405)
              and not GetEventFlag(16009416))):
            """State 1,2"""
            SetEventFlag(16009416, FlagState.On)
            """State 3"""
            # talk:31403100:"It's just as my noble brother says."
            # talk:31403101:"I'm a complete fool. I can't believe I thought I could become\na champion."
            assert t314001600_x44(text1=31403100, mode3=1)
    """State 5"""
    return 0

def t314001600_x12(z5=10, z6=12):
    """State 0"""
    while True:
        """State 5"""
        # actionbutton:6000:"Talk"
        call = t314001600_x14(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                              flag4=6000)
        if call.Done():
            break
        elif (GetDistanceToPlayer() < 9 and not GetEventFlag(1039449305) and not GetEventFlag(1039442721) and not
              GetEventFlag(1039440754)):
            pass
        """State 1,2"""
        SetEventFlag(1039442721, FlagState.On)
        """State 4"""
        # talk:31404000:"Well. Aren't you full of beans."
        # talk:31404001:"No wonder you're covered in muck."
        call = t314001600_x44(text1=31404000, mode3=1)
        if call.Done():
            pass
        elif GetEventFlag(1039449305):
            """State 3"""
            pass
    """State 6"""
    return 0

def t314001600_x13():
    """State 0,2"""
    # actionbutton:6000:"Talk"
    call = t314001600_x14(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000)
    if call.Done():
        """State 3"""
        return 0
    elif GetEventFlag(1039449315):
        """State 1"""
        Quit()

def t314001600_x14(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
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

def t314001600_x15():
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

def t314001600_x16():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t314001600_x17(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t314001600_x33()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t314001600_x15()
    else:
        """State 4,7"""
        call = t314001600_x46()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t314001600_x15()
    """State 9"""
    return 0

def t314001600_x18():
    """State 0,1"""
    assert t314001600_x15()
    """State 2"""
    return 0

def t314001600_x19(flag1=3443, flag2=3441, flag3=3442, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t314001600_x36(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t314001600_x35()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t314001600_x20(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t314001600_x23(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t314001600_x27(val1=val1, z1=z1)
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
            call = t314001600_x29(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t314001600_x40() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t314001600_x25(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t314001600_x21(val2=10, val3=12):
    """State 0,1"""
    call = t314001600_x31(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t314001600_x17(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t314001600_x22(flag1=3443, val2=10, val3=12):
    """State 0,8"""
    assert t314001600_x48()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t314001600_x34()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t314001600_x15()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t314001600_x23(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t314001600_x24(machine1=2000, val8=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t314001600_x14(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000,
                flag12=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t314001600_x24(machine1=_, val8=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val8
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t314001600_x25(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t314001600_x15()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t314001600_x26()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t314001600_x41()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t314001600_x26():
    """State 0,1"""
    assert t314001600_x24(machine1=1101, val8=1101)
    """State 2"""
    return 0

def t314001600_x27(val1=5, z1=1):
    """State 0,2"""
    assert t314001600_x37()
    """State 1"""
    call = t314001600_x28()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t314001600_x39()
    """State 4"""
    return 0

def t314001600_x28():
    """State 0,1"""
    assert t314001600_x24(machine1=1000, val8=1000)
    """State 2"""
    return 0

def t314001600_x29(val5=12):
    """State 0,1"""
    call = t314001600_x30()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t314001600_x40()
    """State 3"""
    return 0

def t314001600_x30():
    """State 0,1"""
    assert t314001600_x24(machine1=1100, val8=1100)
    """State 2"""
    return 0

def t314001600_x31(val2=10, val3=12):
    """State 0,5"""
    assert t314001600_x48()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t314001600_x32()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t314001600_x42()
    """Unused"""
    """State 6"""
    return 0

def t314001600_x32():
    """State 0,2"""
    call = t314001600_x24(machine1=1102, val8=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t314001600_x33():
    """State 0,1"""
    assert t314001600_x24(machine1=1001, val8=1001)
    """State 2"""
    return 0

def t314001600_x34():
    """State 0,1"""
    assert t314001600_x24(machine1=1103, val8=1103)
    """State 2"""
    return 0

def t314001600_x35():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t314001600_x36(flag1=3443, flag2=3441, flag3=3442, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t314001600_x20(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t314001600_x22(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t314001600_x21(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t314001600_x47() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t314001600_x37():
    """State 0,1"""
    assert t314001600_x38()
    """State 2"""
    return 0

def t314001600_x38():
    """State 0,1"""
    assert t314001600_x24(machine1=1104, val8=1104)
    """State 2"""
    return 0

def t314001600_x39():
    """State 0,1"""
    call = t314001600_x24(machine1=1201, val8=1201)
    if call.Get() == 1:
        """State 2"""
        assert t314001600_x18()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t314001600_x40():
    """State 0,1"""
    call = t314001600_x24(machine1=1300, val8=1300)
    if call.Get() == 1:
        """State 2"""
        assert t314001600_x18()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t314001600_x41():
    """State 0,1"""
    call = t314001600_x24(machine1=1301, val8=1301)
    if call.Get() == 1:
        """State 2"""
        assert t314001600_x18()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t314001600_x42():
    """State 0,1"""
    call = t314001600_x24(machine1=1302, val8=1302)
    if call.Get() == 1:
        """State 2"""
        assert t314001600_x18()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t314001600_x43(text2=_, mode4=1):
    """State 0,4"""
    assert t314001600_x16() and CheckSpecificPersonTalkHasEnded(0)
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

def t314001600_x44(text1=_, mode3=1):
    """State 0,4"""
    assert t314001600_x45() and CheckSpecificPersonTalkHasEnded(0)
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

def t314001600_x45():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t314001600_x46():
    """State 0,1"""
    assert t314001600_x24(machine1=1002, val8=1002)
    """State 2"""
    return 0

def t314001600_x47():
    """State 0,1"""
    assert t314001600_x15()
    """State 2"""
    return 0

def t314001600_x48():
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

