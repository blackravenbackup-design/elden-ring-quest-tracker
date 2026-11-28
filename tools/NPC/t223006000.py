# -*- coding: utf-8 -*-
def t223006000_1():
    """State 0,1"""
    # actionbutton:6280:"Talk"
    t223006000_x52(flag1=3943, flag2=3941, flag3=3942, val1=5, val2=10, val3=12, val4=50, val5=50, actionbutton1=6280,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    Quit()

def t223006000_1000():
    """State 0,2,3"""
    assert t223006000_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t223006000_1001():
    """State 0,2,3"""
    assert t223006000_x1()
    """State 1"""
    EndMachine(1001)
    Quit()

def t223006000_1101():
    """State 0,2,3"""
    assert t223006000_x2()
    """State 1"""
    EndMachine(1101)
    Quit()

def t223006000_1102():
    """State 0,2,3"""
    t223006000_x3()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t223006000_1103():
    """State 0,2,3"""
    assert t223006000_x4()
    """State 1"""
    EndMachine(1103)
    Quit()

def t223006000_2000():
    """State 0,2,3"""
    assert t223006000_x5(val6=50, z5=50)
    """State 1"""
    EndMachine(2000)
    Quit()

def t223006000_x0():
    """State 0,1"""
    if GetEventFlag(3945):
        """State 7"""
        assert t223006000_x6()
    elif GetEventFlag(3946):
        """State 8"""
        assert t223006000_x7()
    elif GetEventFlag(3947):
        """State 3"""
        if not GetEventFlag(1039402712):
            """State 5"""
            SetEventFlag(1039402711, FlagState.Off)
        else:
            """State 4"""
            SetEventFlag(1039402711, FlagState.On)
            """State 6"""
            SetEventFlag(1039402712, FlagState.Off)
        """State 9"""
        def WhilePaused():
            RequestAnimationIf(not GetEventFlag(1039402711), 20030, -1)
            RequestAnimationIf(GetEventFlag(1039402711), 20039, -1)
        assert t223006000_x8()
    elif GetEventFlag(3948):
        """State 10"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        def ExitPause():
            SetEventFlag(1039402711, FlagState.On)
        assert t223006000_x42()
    else:
        """State 2"""
        pass
    """State 11"""
    return 0

def t223006000_x1():
    """State 0,1"""
    if not GetEventFlag(1039409255):
        """State 4"""
        # talk:22380200:"No..."
        # talk:22380201:"I never wanted this..."
        assert t223006000_x78(text1=22380200, mode3=1)
    elif not GetEventFlag(1039519206):
        """State 2"""
        # talk:22381300:"Oh, master, what have I done..."
        # talk:22381301:"Master! Master!"
        assert t223006000_x78(text1=22381300, mode3=1)
    else:
        """State 3"""
        # talk:22382300:"M'lord, what have I done..."
        # talk:22382301:"M'lord! M'lord!"
        assert t223006000_x78(text1=22382300, mode3=1)
    """State 5"""
    return 0

def t223006000_x2():
    """State 0,1"""
    if not GetEventFlag(3946):
        """State 2,6"""
        if not GetEventFlag(1039409255):
            """State 7"""
            assert t223006000_x15()
        else:
            """State 8"""
            assert t223006000_x40()
    elif True:
        """State 4"""
        """State 5"""
        pass
    else:
        """State 3"""
        pass
    """State 9"""
    return 0

def t223006000_x3():
    """State 0,1"""
    if not GetEventFlag(3946):
        """State 3,5"""
        if not GetEventFlag(1039409255):
            """State 6"""
            assert t223006000_x13()
        else:
            """State 7"""
            assert t223006000_x12()
    else:
        """State 4"""
        pass
    """State 2"""
    Quit()
    """Unused"""
    """State 8"""
    return 0

def t223006000_x4():
    """State 0,1,2"""
    if not GetEventFlag(1039409255):
        """State 5"""
        # talk:22380300:"Mum..."
        # talk:22380301:"I've... I've let you down..."
        assert t223006000_x78(text1=22380300, mode3=1)
    elif not GetEventFlag(1039519206):
        """State 3"""
        # talk:22381400:"Master..."
        # talk:22381401:"I've failed you...please, forgive me."
        assert t223006000_x78(text1=22381400, mode3=1)
    else:
        """State 4"""
        # talk:22382400:"M'lord..."
        # talk:22382401:"I've failed you...please, forgive me."
        assert t223006000_x78(text1=22382400, mode3=1)
    """State 6"""
    return 0

def t223006000_x5(val6=50, z5=50):
    """State 0"""
    while Loop('mainloop'):
        """State 1"""
        if GetEventFlag(3945):
            """State 2,11"""
            call = t223006000_x10(val6=val6, z5=z5)
            if call.Done():
                break
            elif not GetEventFlag(3945):
                pass
        elif GetEventFlag(3946):
            """State 3,12"""
            call = t223006000_x11(val6=val6, z5=z5)
            if call.Done():
                break
            elif not GetEventFlag(3946):
                pass
        elif GetEventFlag(3947):
            """State 4,7"""
            SetUpdateDistance(100)
            while True:
                """State 13"""
                # actionbutton:6000:"Talk"
                call = t223006000_x46(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                                      flag4=6000)
                if call.Done():
                    """State 8"""
                    SetUpdateDistance(17)
                    Break('mainloop')
                elif not GetEventFlag(3947):
                    break
                elif GetDistanceToPlayer() > 80 and GetEventFlag(1039402712):
                    """State 6"""
                    RequestAnimation(20039, -1)
                    SetEventFlag(1039402711, FlagState.Off)
                    SetEventFlag(1039402712, FlagState.Off)
            """State 9"""
            SetUpdateDistance(17)
        else:
            """State 5,10"""
            # actionbutton:6000:"Talk"
            call = t223006000_x46(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                                  flag4=6000)
            if call.Done():
                break
            elif GetEventFlag(3945) or GetEventFlag(3946):
                pass
    """State 14"""
    return 0

def t223006000_x6():
    """State 0,1"""
    if not GetEventFlag(1043379355):
        """State 2,7"""
        # talk:22300300:"Hm? Oh, yes, I remember."
        # talk:22300301:"Some clod turned me into a tree."
        # talk:22300302:"You were just breaking the spell, weren't you."
        # talk:22300303:"Thank you. The name's Boc."
        # talk:22300304:"I was pushed out of the cave. Told not to come back, not ever."
        # talk:22300305:"Then I ended up as a tree."
        # talk:22300306:"Lucky you came along, really."
        def WhilePaused():
            RequestAnimation(20030, -1)
        assert t223006000_x77(text2=22300300, mode4=1)
        """State 5"""
        SetEventFlag(1043379355, FlagState.On)
        """State 6"""
        SetEventFlag(1043379352, FlagState.On)
    elif not GetEventFlag(1043379356):
        """State 3,9"""
        def WhilePaused():
            RequestAnimation(20030, -1)
        assert t223006000_x14()
    else:
        """State 4,8"""
        # talk:22300500:"Right, but I'll need a moment."
        # talk:22300501:"I-I'm frightened of them... So I have to gather myself."
        # talk:22300502:"My knees start knockin'...just thinking about that god-awful cave on the shore..."
        def WhilePaused():
            RequestAnimation(20030, -1)
        assert t223006000_x77(text2=22300500, mode4=1)
    """State 10"""
    return 0

def t223006000_x7():
    """State 0,1"""
    if not GetEventFlag(31159206):
        """State 2,5"""
        def WhilePaused():
            RequestAnimation(20040, -1)
        assert t223006000_x9()
    else:
        """State 3,4"""
        # talk:22301200:"Thank you."
        # talk:22301201:"You're very kind."
        # talk:22301202:"I always wanted to be a seamster, l-like my mum."
        # talk:22301203:"Then, I suppose I can't just curl up and die, can I."
        def WhilePaused():
            RequestAnimation(20035, -1)
        assert t223006000_x77(text2=22301200, mode4=1)
    """State 6"""
    return 0

def t223006000_x8():
    """State 0,1"""
    assert t223006000_x16()
    """State 2"""
    SetEventFlag(1039402711, FlagState.Off)
    assert t223006000_x18()
    """State 3"""
    return 0

def t223006000_x9():
    """State 0,16"""
    # talk:22301000:"Oh, what are you doing here?"
    # talk:22301001:"You must leave this place at once. They'll rush in and beat you to a pulp."
    # talk:22301002:"You'll end up just like me."
    assert t223006000_x77(text2=22301000, mode4=1)
    """State 1"""
    SetEventFlag(31159205, FlagState.On)
    """State 14"""
    SetEventFlag(31159202, FlagState.On)
    """State 2"""
    # goods:8161:Sewing Needle
    if ComparePlayerInventoryNumber(ItemType.Goods, 8161, CompareType.GreaterOrEqual, 1, False):
        """State 3,5"""
        ClearPreviousMenuSelection()
        ClearTalkListData()
        """State 6"""
        # action:22231000:"Give the Sewing Needle"
        AddTalkListData(1, 22231000, -1)
        # action:22231001:"Don't give it"
        AddTalkListData(2, 22231001, -1)
        """State 7"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 8"""
        if GetTalkListEntryResult() == 1:
            """State 9,17"""
            # talk:22301100:"Wait, is that what I think it is?"
            # talk:22301101:"You got it back for me? My sewing needle!"
            assert t223006000_x77(text2=22301100, mode4=1)
            """State 11"""
            SetEventFlag(31159206, FlagState.On)
            """State 12"""
            # goods:8161:Sewing Needle
            PlayerEquipmentQuantityChange(ItemType.Goods, 8161, -1)
            """State 15"""
            TurnCharacterToFaceEntity(-1, 10000, -1, -1)
            assert GetCurrentStateElapsedFrames() > 1 and GetWhetherChrEventAnimHasEnded(10000)
            """State 13"""
            TurnCharacterToFaceEntity(90000, 10000, -1, -1)
            def WhilePaused():
                RequestAnimation(20042, -1)
            assert GetCurrentStateElapsedTime() > 10
            """State 18"""
            # talk:22301103:"<sob>"
            # talk:22301104:"What made you go and do a thing like that..."
            # talk:22301105:"My mum was a seamstress..."
            # talk:22301106:"...and that sewing kit was all I had to remember her by."
            # talk:22301107:"I always wanted to be just like sweet old Mum."
            # talk:22301108:"Then, I suppose I-I can't just curl up and die, can I."
            assert t223006000_x77(text2=22301103, mode4=1)
        else:
            """State 10"""
            pass
    else:
        """State 4"""
        pass
    """State 19"""
    return 0

def t223006000_x10(val6=50, z5=50):
    """State 0"""
    while True:
        """State 9"""
        # actionbutton:6280:"Talk"
        call = t223006000_x46(actionbutton1=6280, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                              flag4=6000)
        if call.Done():
            break
        elif (GetEventFlag(1043372732) and not GetEventFlag(1043372733) and not GetEventFlag(1043379357) and GetDistanceToPlayer()
              < val6):
            """State 1,3"""
            SetEventFlag(1043372733, FlagState.On)
            """State 10"""
            # talk:22300100:"Oi! You there!"
            # talk:22300101:"Could you help us out, cully?"
            assert t223006000_x78(text1=22300100, mode3=1)
        elif (GetEventFlag(1043372734) and not GetEventFlag(1043372735) and not GetEventFlag(1043379357) and GetDistanceToPlayer()
              < val6):
            """State 5,6"""
            SetEventFlag(1043372735, FlagState.On)
            """State 12"""
            # talk:22300103:"You, yeah, you there!"
            # talk:22300104:"Stop pretending you can't see me!"
            assert t223006000_x78(text1=22300103, mode3=1)
        elif (GetEventFlag(1043372736) and not GetEventFlag(1043372737) and not GetEventFlag(1043379357) and GetDistanceToPlayer()
              < val6):
            """State 7,8"""
            SetEventFlag(1043372737, FlagState.On)
            """State 13"""
            # talk:22300106:"Why won't anyone look me in the eye?"
            # talk:22300107:"I-I'm not that ugly, am I?"
            assert t223006000_x78(text1=22300106, mode3=1)
        elif GetEventFlag(1043379357) and not GetEventFlag(1043379358) and GetDistanceToPlayer() < val6:
            """State 2,4"""
            SetEventFlag(1043379358, FlagState.On)
            """State 11"""
            # talk:22300200:"Ow!"
            # talk:22300201:"What'd you go and do that for!"
            assert t223006000_x78(text1=22300200, mode3=1)
    """State 14"""
    return 0

def t223006000_x11(val6=50, z5=50):
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6280:"Talk"
        call = t223006000_x46(actionbutton1=6280, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                              flag4=6000)
        if call.Done():
            break
        elif not GetEventFlag(31152700) and not GetEventFlag(31159205) and GetDistanceToPlayer() < val6:
            """State 1,2"""
            SetEventFlag(31152700, FlagState.On)
            """State 4"""
            # talk:22301300:"Oh..."
            # talk:22301301:"It...hurts..."
            # talk:22301302:"Ooh..."
            assert t223006000_x78(text1=22301300, mode3=1)
    """State 5"""
    return 0

def t223006000_x12():
    """State 0,2"""
    if not GetEventFlag(1043379353):
        """State 3,7"""
        SetEventFlag(1043379353, FlagState.On)
        """State 6"""
        SetEventFlag(1043372730, FlagState.On)
        """State 9"""
        if not GetEventFlag(1039519206):
            """State 10"""
            # talk:22381200:"Oh, my..."
            # talk:22381201:"Master, is that the truth, your heart of hearts? My, oh my..."
            # talk:22381202:"Ah...aaah!"
            assert t223006000_x78(text1=22381200, mode3=1)
        else:
            """State 11"""
            # talk:22382200:"Oh, my..."
            # talk:22382201:"M'lord, is that the truth, your heart of hearts? My, oh my..."
            # talk:22382202:"Ah...aaah!"
            assert t223006000_x78(text1=22382200, mode3=1)
    elif not GetEventFlag(1043372730):
        """State 4,8"""
        SetEventFlag(1043372730, FlagState.On)
    else:
        """State 5"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 12"""
    return 0

def t223006000_x13():
    """State 0,2"""
    if not GetEventFlag(1043379353):
        """State 3,7"""
        SetEventFlag(1043379353, FlagState.On)
        """State 6"""
        SetEventFlag(1043372730, FlagState.On)
        """State 9"""
        # talk:22380100:"Oh, now, you too, is it?"
        # talk:22380101:"The story of my rotten life..."
        # talk:22380102:"Ah...aaah!"
        assert t223006000_x78(text1=22380100, mode3=1)
    elif not GetEventFlag(1043372730):
        """State 4,8"""
        SetEventFlag(1043372730, FlagState.On)
    else:
        """State 5"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 10"""
    return 0

def t223006000_x14():
    """State 0,2"""
    # talk:22300400:"Oh, what a shame."
    # talk:22300401:"When they threw me out of the cave, they took everything I owned,"
    # talk:22300402:"and so this is all I have to express my thanks."
    # talk:22300403:"I hope you can forgive me."
    assert t223006000_x77(text2=22300400, mode4=1)
    """State 1"""
    SetEventFlag(1043379356, FlagState.On)
    """State 4"""
    # lot:102710:Mushroom
    assert t223006000_x49(lot1=102710)
    """State 3"""
    # talk:22300405:"Or, if you can afford to wait for a while,"
    # talk:22300406:"I could sneak back into the cave, and bring back something of actual value."
    # talk:22300407:"Then I'd be of some real use to you, I reckon."
    assert t223006000_x77(text2=22300405, mode4=1)
    """State 5"""
    return 0

def t223006000_x15():
    """State 0,1"""
    if not GetEventFlag(1043372731):
        """State 2,5"""
        SetEventFlag(1043372731, FlagState.On)
        """State 7"""
        # talk:22380000:"Ow!"
        assert t223006000_x78(text1=22380000, mode3=1)
    elif not GetEventFlag(1043372738):
        """State 3,6"""
        SetEventFlag(1043372738, FlagState.On)
        """State 8"""
        # talk:22380002:"Why'd you go and do that?"
        # talk:22380003:"It's because I'm ugly, isn't it?"
        assert t223006000_x78(text1=22380002, mode3=1)
    else:
        """State 4"""
        pass
    """State 9"""
    return 0

def t223006000_x16():
    """State 0,1"""
    if not GetEventFlag(1039409255):
        """State 4"""
        # talk:22302000:"Good to see you! Master."
        # talk:22302001:"Do you remember me? Boc, the demi-human."
        # talk:22302002:"You helped me before, and retrieved my sewing needle."
        # talk:22302003:"Please, master."
        # talk:22302004:"Allow me to serve you, as your seamster."
        # talk:22302005:"I can't make nothing from scratch, but…"
        # talk:22302006:"I'm happy to make adjustments to your garments."
        assert t223006000_x76(text3=22302000, flag9=1039409255, mode5=1)
    elif not GetEventFlag(1039519206):
        """State 2"""
        # talk:22302100:"Boc the seamster, at your service, Master."
        # talk:22302101:"Ready to make adjustments to your garments."
        assert t223006000_x77(text2=22302100, mode4=1)
    else:
        """State 3"""
        # talk:22304300:"Boc the seamster, at your service, m'lord."
        # talk:22304301:"Ready to make adjustments to your garments."
        assert t223006000_x77(text2=22304300, mode4=1)
    """State 5"""
    return 0

def t223006000_x17():
    """State 0,11"""
    # talk:22304000:"Master, may I ask you something?"
    # talk:22304001:"Would you mind if I called you lord?"
    # talk:22304002:"I heard that you and the other Tarnished seek the throne of the Elden Lord."
    # talk:22304003:"Well, I know that you will be the one,"
    # talk:22304004:"and you'd make just the manner of kind-hearted lord that I'd wish for."
    # talk:22304005:"So, please, if you would."
    # talk:22304006:"Allow me to call you lord."
    assert t223006000_x77(text2=22304000, mode4=1)
    """State 1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:22231002:"You may call me lord"
    AddTalkListData(1, 22231002, -1)
    # action:22231003:"Don't call me that"
    AddTalkListData(2, 22231003, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    """State 6"""
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 7"""
    if GetTalkListEntryResult() == 1:
        """State 13"""
        # talk:22304100:"You don't say! Thank you, thank you!"
        # talk:22304101:"M'lord, m'lord, m'lord!"
        # talk:22304102:"Please, become Elden Lord."
        # talk:22304103:"And please, let I, Boc the seamster, remain at your side."
        assert t223006000_x76(text3=22304100, flag9=1039519206, mode5=1)
        """State 9"""
        if not GetEventFlag(60805):
            """State 8"""
            # gesture:5:My Lord
            AcquireGesture(5)
            SetEventFlag(60805, FlagState.On)
            """State 4"""
            Label('L0')
            SetEventFlag(1039519205, FlagState.On)
        else:
            """State 10"""
            Goto('L0')
    elif GetTalkListEntryResult() == 2:
        """State 12"""
        # talk:22304200:"No, and why would you..."
        # talk:22304201:"Forgive me, for overstepping my bounds. I didn't mean it."
        assert t223006000_x77(text2=22304200, mode4=1)
        Goto('L0')
    else:
        """State 5"""
        pass
    """State 14"""
    return 0

def t223006000_x18():
    """State 0"""
    while True:
        """State 1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 8"""
        assert t223006000_x20()
        """State 11"""
        assert t223006000_x27()
        """State 2"""
        # action:22230000:"Alter garments"
        AddTalkListData(1, 22230000, -1)
        # action:22230011:"I have a favor to ask"
        AddTalkListDataIf(GetEventFlag(1039519208), 10, 22230011, -1)
        # action:22230012:"You may call me lord"
        AddTalkListDataIf(GetEventFlag(1039519207), 10, 22230012, -1)
        # action:22230001:"Don't tell me..."
        AddTalkListDataIf(GetEventFlag(1039409256), 25, 22230001, -1)
        # action:22230002:"I'm sorry..."
        AddTalkListDataIf(GetEventFlag(1036489205), 25, 22230002, -1)
        # action:22230003:"Give the Gold Sewing Needle"
        AddTalkListDataIf(GetEventFlag(1036489207), 25, 22230003, -1)
        # action:22230004:"Surely she'd be happy for you?"
        AddTalkListDataIf(GetEventFlag(1036489209), 25, 22230004, -1)
        # action:22230009:"I heard a voice"
        AddTalkListDataIf(GetEventFlag(1039409258), 50, 22230009, -1)
        # action:22230013:"Did you see it?"
        AddTalkListDataIf(GetEventFlag(11109307), 25, 22230013, -1)
        # action:22230010:"The voice was mine"
        AddTalkListDataIf(GetEventFlag(1039409261), 50, 22230010, -1)
        # action:22230005:"Have you ever thought so?"
        AddTalkListDataIf(GetEventFlag(11109805), 50, 22230005, -1)
        # action:22230007:"Please wait"
        AddTalkListDataIf(GetEventFlag(11109809), 50, 22230007, -1)
        # action:22230006:"Give a Larval Tear"
        AddTalkListDataIf(GetEventFlag(11109807), 50, 22230006, -1)
        # action:22230008:"What do you really think?"
        AddTalkListDataIf(GetEventFlag(11109811), 55, 22230008, -1)
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 3"""
        ShowShopMessage(TalkOptionsType.Regular)
        """State 5"""
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 6"""
            OpenTailoringShop(110000, 110399)
            """State 7"""
            assert not (CheckSpecificPersonMenuIsOpen(26, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 10:
            """State 14"""
            assert t223006000_x45() and CheckSpecificPersonTalkHasEnded(0)
        elif GetTalkListEntryResult() == 25:
            """State 9"""
            assert t223006000_x21() and CheckSpecificPersonTalkHasEnded(0)
        elif GetTalkListEntryResult() == 50:
            """State 12"""
            assert t223006000_x28() and CheckSpecificPersonTalkHasEnded(0)
        elif GetTalkListEntryResult() == 55:
            """State 13"""
            assert t223006000_x36() and CheckSpecificPersonTalkHasEnded(0)
        else:
            """State 10"""
            def ExitPause():
                RequestAnimation(20038, -1)
            assert t223006000_x22()
            """State 15"""
            return 0

def t223006000_x19():
    """State 0,1"""
    if not GetEventFlag(1039409257):
        """State 2"""
        SetEventFlag(1039409256, FlagState.On)
        """State 4"""
        return 0
    else:
        """State 3,5"""
        return 1

def t223006000_x20():
    """State 0,1"""
    SetEventFlag(1039409256, FlagState.Off)
    SetEventFlag(1039409258, FlagState.Off)
    SetEventFlag(1039409261, FlagState.Off)
    SetEventFlag(1036489205, FlagState.Off)
    SetEventFlag(1036489207, FlagState.Off)
    SetEventFlag(1036489209, FlagState.Off)
    SetEventFlag(1039519207, FlagState.Off)
    SetEventFlag(11109807, FlagState.Off)
    SetEventFlag(11109809, FlagState.Off)
    SetEventFlag(11109811, FlagState.Off)
    SetEventFlag(11109805, FlagState.Off)
    SetEventFlag(1039519208, FlagState.Off)
    SetEventFlag(11109307, FlagState.Off)
    """State 2"""
    return 0

def t223006000_x21():
    """State 0,1"""
    if GetEventFlag(1039409256):
        """State 2"""
        assert t223006000_x29()
    elif GetEventFlag(1036489205):
        """State 3"""
        assert t223006000_x30()
    elif GetEventFlag(1036489207):
        """State 4"""
        assert t223006000_x31()
    elif GetEventFlag(1036489209):
        """State 5"""
        assert t223006000_x32()
    elif GetEventFlag(11109307):
        """State 6"""
        assert t223006000_x44()
    """State 7"""
    return 0

def t223006000_x22():
    """State 0,2"""
    SetEventFlag(1039402712, FlagState.On)
    """State 1"""
    if not GetEventFlag(1039519206):
        """State 3"""
        # talk:22302200:"Oh, going so soon?"
        # talk:22302201:"Please, do be safe on your journeys."
        assert t223006000_x77(text2=22302200, mode4=1)
    else:
        """State 4"""
        # talk:22304400:"Going already, m'lord?"
        # talk:22304401:"Please, do be safe on your journeys."
        assert t223006000_x77(text2=22304400, mode4=1)
    """State 5"""
    return 0

def t223006000_x23():
    """State 0,6"""
    assert t223006000_x41()
    """State 5"""
    if GetEventFlag(1039409257) and not GetEventFlag(1036489206) and GetEventFlag(1036489211):
        """State 1"""
        SetEventFlag(1036489205, FlagState.On)
    # goods:8162:Gold Sewing Needle
    elif (ComparePlayerInventoryNumber(ItemType.Goods, 8162, CompareType.GreaterOrEqual, 1, False) and GetEventFlag(1036489206)
          and not GetEventFlag(1036489208)):
        """State 2"""
        SetEventFlag(1036489207, FlagState.On)
    elif GetEventFlag(1036489208) and not GetEventFlag(1036489210):
        """State 3"""
        SetEventFlag(1036489209, FlagState.On)
    else:
        """State 4,8"""
        return 1
    """State 7"""
    return 0

def t223006000_x24():
    """State 0,1"""
    if GetEventFlag(1039402710) and not GetEventFlag(1039409259):
        """State 2"""
        SetEventFlag(1039409258, FlagState.On)
    elif GetEventFlag(1039409259) and not GetEventFlag(1039409260):
        """State 3"""
        SetEventFlag(1039409261, FlagState.On)
    else:
        """State 4"""
        pass
    """State 5"""
    return 0

def t223006000_x25():
    """State 0,1"""
    if GetEventFlag(1036489208) and not GetEventFlag(1039519205):
        """State 4"""
        SetEventFlag(1039519208, FlagState.On)
    elif not GetEventFlag(1039519206) and GetEventFlag(1039519205):
        """State 2"""
        SetEventFlag(1039519207, FlagState.On)
    else:
        """State 3,6"""
        return 1
    """State 5"""
    return 0

def t223006000_x26():
    """State 0,9"""
    if GetEventFlag(11109806) and not GetEventFlag(11109808) and not GetEventFlag(11109812):
        """State 7"""
        if GetEventFlag(11109304):
            """State 4"""
            SetEventFlag(11109811, FlagState.On)
        else:
            """State 8"""
            pass
    else:
        pass
    """State 1"""
    if GetEventFlag(9118) and GetEventFlag(1036489208) and not GetEventFlag(11109806):
        """State 2"""
        SetEventFlag(11109805, FlagState.On)
    # goods:8185:Larval Tear
    # goods:2008033:Larval Tear
    elif ((ComparePlayerInventoryNumber(ItemType.Goods, 8185, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Goods,
          2008033, CompareType.GreaterOrEqual, 1, False)) and GetEventFlag(11109806) and not GetEventFlag(11109808)):
        """State 3"""
        SetEventFlag(11109807, FlagState.On)
    elif GetEventFlag(11109808):
        """State 6"""
        SetEventFlag(11109809, FlagState.On)
    else:
        """State 5"""
        pass
    """State 10"""
    return 0

def t223006000_x27():
    """State 0,1"""
    if GetEventFlag(11109819) and not GetEventFlag(1039409260):
        """State 8"""
        assert t223006000_x26()
        """State 10"""
        Label('L0')
        call = t223006000_x43()
        if call.Get() == 1:
            """State 6"""
            Label('L1')
            call = t223006000_x23()
            if call.Get() == 1:
                """State 5"""
                Label('L2')
                call = t223006000_x19()
                if call.Get() == 1:
                    """State 2"""
                    Label('L3')
                elif call.Done():
                    pass
            elif call.Done():
                pass
        elif call.Done():
            pass
    elif GetEventFlag(11109819):
        Goto('L0')
    elif GetEventFlag(1036489213) or GetEventFlag(1039519209) or GetEventFlag(11109819):
        Goto('L1')
    elif GetEventFlag(1039409264) or GetEventFlag(1036489213) or GetEventFlag(1039519209) or GetEventFlag(11109819):
        Goto('L2')
    else:
        Goto('L3')
    """State 9"""
    assert t223006000_x24()
    """State 3"""
    if GetEventFlag(1039519209) or GetEventFlag(11109819):
        """State 7"""
        assert t223006000_x25()
    else:
        """State 4"""
        pass
    """State 11"""
    return 0

def t223006000_x28():
    """State 0,1"""
    if GetEventFlag(1039409258):
        """State 2"""
        assert t223006000_x38()
    elif GetEventFlag(1039409261):
        """State 3"""
        assert t223006000_x39()
    elif GetEventFlag(11109805):
        """State 4"""
        assert t223006000_x34()
    elif GetEventFlag(11109807):
        """State 5"""
        assert t223006000_x35()
    elif GetEventFlag(11109809):
        """State 6"""
        assert t223006000_x37()
    """State 7"""
    return 0

def t223006000_x29():
    """State 0,1"""
    # talk:22302300:"Master, I was wondering..."
    # talk:22302301:"Do you ever...make adjustments to your garb yourself?"
    # talk:22302302:"I would, well, rather you let me do the job when possible, please."
    # talk:22302303:"I don't ask anything in return, you know, and, well..."
    # talk:22302304:"I am your personal seamster, after all!"
    assert t223006000_x76(text3=22302300, flag9=1039409257, mode5=1)
    """State 2"""
    return 0

def t223006000_x30():
    """State 0,1"""
    # talk:22303000:"Master, my apologies."
    # talk:22303001:"Your wardrobe includes the garb of old demigods,"
    # talk:22303002:"and I'm afraid I can't make adjustments to them."
    # talk:22303003:"My mum told me once."
    # talk:22303004:"That a royal seamster would do them up in a jiffy."
    # talk:22303005:"Just wait, master. Before long, I'll be that good, too!"
    assert t223006000_x76(text3=22303000, flag9=1036489206, mode5=1)
    """State 2"""
    return 0

def t223006000_x31():
    """State 0,2"""
    # talk:22303100:"Is that a gift for my undeserving self?"
    # talk:22303101:"Thank you kindly. But what on earth could it..."
    # talk:22303102:"Oh!"
    # talk:22303103:"Amazing! I've never seen a golden needle, not in all my life!"
    # talk:22303104:"With a spectacular royal crest, to boot..."
    # talk:22303105:"Are you certain that this is for me?"
    # talk:22303106:"Oh, I can hardly believe it."
    # talk:22303107:"Have faith in me, Master!"
    # talk:22303108:"I'll polish my craft enough that I deserve this golden gift!"
    # talk:22303109:"I'll be the golden seamster, Boc!"
    # talk:22303110:"Now I'll be able to sew anything, even the threads of the demigods!"
    assert t223006000_x76(text3=22303100, flag9=1036489208, mode5=1)
    """State 1"""
    # goods:8162:Gold Sewing Needle
    PlayerEquipmentQuantityChange(ItemType.Goods, 8162, -1)
    """State 3"""
    return 0

def t223006000_x32():
    """State 0,1"""
    # talk:22303200:"Do you think that Mum would be pleased if she knew?"
    # talk:22303201:"That I'm as good as any royal seamster, now."
    # talk:22303202:"Oh, it's still not enough."
    # talk:22303203:"I need to learn how to sew from scratch, like her."
    assert t223006000_x76(text3=22303200, flag9=1036489210, mode5=1)
    """State 2"""
    return 0

def t223006000_x33():
    """State 0,4"""
    # talk:22304100:"You don't say! Thank you, thank you!"
    # talk:22304101:"M'lord, m'lord, m'lord!"
    # talk:22304102:"Please, become Elden Lord."
    # talk:22304103:"And please, let I, Boc the seamster, remain at your side."
    assert t223006000_x76(text3=22304100, flag9=1039519206, mode5=1)
    """State 2"""
    if not GetEventFlag(60805):
        """State 1"""
        # gesture:5:My Lord
        AcquireGesture(5)
        SetEventFlag(60805, FlagState.On)
    else:
        """State 3"""
        pass
    """State 5"""
    return 0

def t223006000_x34():
    """State 0,1"""
    if not GetEventFlag(1039519206):
        """State 2"""
        # talk:22305400:"Master... Have you ever wished you might be born again?"
        # talk:22305401:"Well, they say that Rennala of Raya Lucaria"
        # talk:22305402:"has the power to help people be reborn."
        # talk:22305403:"Oh? Me? Reborn?"
        # talk:22305404:"Oh, look at me. When you're this ugly..."
        # talk:22305405:"well, being reborn? It would hardly make a difference, I'm afraid."
        assert t223006000_x76(text3=22305400, flag9=11109806, mode5=1)
    else:
        """State 3"""
        # talk:22305000:"M'lord... Have you ever wished you might be born again?"
        # talk:22305001:"Well, they say that Rennala of Raya Lucaria"
        # talk:22305002:"has the power to help people be reborn."
        # talk:22305003:"Oh? Me? Reborn?"
        # talk:22305004:"Oh, look at me. When you're this ugly..."
        # talk:22305005:"well, being reborn? It would hardly make a difference, I'm afraid."
        assert t223006000_x76(text3=22305000, flag9=11109806, mode5=1)
    """State 4"""
    return 0

def t223006000_x35():
    """State 0,2"""
    if not GetEventFlag(1039519206):
        """State 6"""
        # talk:22305500:"Master, what's this?"
        # talk:22305501:"Oh! Oh!"
        # talk:22305502:"It can't be… For my rebirth?"
        # talk:22305503:"But these are precious, are you certain that it's for me?"
        # talk:22305504:"Oh..."
        # talk:22305505:"Master, how did you know?"
        assert t223006000_x76(text3=22305500, flag9=11109808, mode5=1)
    else:
        """State 7"""
        # talk:22305100:"M'lord, what's this?"
        # talk:22305101:"Oh! Oh!"
        # talk:22305102:"It can't be… For my rebirth?"
        # talk:22305103:"But these are precious, are you certain that it's for me?"
        # talk:22305104:"Oh..."
        # talk:22305105:"M'lord, how did you know?"
        # talk:22305106:"It was my only wish, that I might honour you with a decent appearance."
        assert t223006000_x76(text3=22305100, flag9=11109808, mode5=1)
    """State 3,4"""
    # goods:8185:Larval Tear
    if ComparePlayerInventoryNumber(ItemType.Goods, 8185, CompareType.GreaterOrEqual, 1, False):
        """State 1"""
        # goods:8185:Larval Tear
        PlayerEquipmentQuantityChange(ItemType.Goods, 8185, -1)
    else:
        """State 5"""
        # goods:2008033:Larval Tear
        PlayerEquipmentQuantityChange(ItemType.Goods, 2008033, -1)
    """State 8"""
    return 0

def t223006000_x36():
    """State 0,1"""
    if not GetEventFlag(1039519206):
        """State 2"""
        # talk:22305700:"Master."
        # talk:22305701:"In all honesty, what do you think of me?"
        # talk:22305702:"Am I fit to serve you, master, in all my ugliness?"
        # talk:22305703:"Must I be reborn, no matter what ill fate awaits me?"
        # talk:22305704:"Oh, I'm such a fool."
        # talk:22305705:"I don't even have answers to the simplest of questions."
        assert t223006000_x76(text3=22305700, flag9=11109812, mode5=1)
    else:
        """State 3"""
        # talk:22305300:"M'lord."
        # talk:22305301:"In all honesty, what do you think of me?"
        # talk:22305302:"Am I fit to serve a lord such as you, in all my ugliness?"
        # talk:22305303:"Must I be reborn, no matter what ill fate awaits me?"
        # talk:22305304:"Oh, I'm such a fool."
        # talk:22305305:"I don't even have answers to the simplest of questions."
        assert t223006000_x76(text3=22305300, flag9=11109812, mode5=1)
    """State 4"""
    return 0

def t223006000_x37():
    """State 0,1"""
    if not GetEventFlag(1039519206):
        """State 2"""
        # talk:22305600:"Master, it shouldn't take me long."
        # talk:22305601:"I'm off to see Rennala of Raya Lucaria."
        # talk:22305602:"I'll be reborn, fresh and new."
        assert t223006000_x76(text3=22305600, flag9=11109810, mode5=1)
    else:
        """State 3"""
        # talk:22305200:"M'lord, it shouldn't take me long."
        # talk:22305201:"I'm off to see Rennala of Raya Lucaria."
        # talk:22305202:"I'll be reborn, fresh and new."
        assert t223006000_x76(text3=22305200, flag9=11109810, mode5=1)
    """State 4"""
    return 0

def t223006000_x38():
    """State 0,6"""
    if not GetEventFlag(1039519206):
        """State 11"""
        # talk:22306500:"Did I just hear my mum speaking?"
        # talk:22306501:"Thank you very much."
        # talk:22306502:"Mum was always the only one who said I was beautiful."
        # talk:22306503:"And now, my kind master let me hear her voice."
        # talk:22306504:"Please, if I may dream, just once..."
        # talk:22306505:"Do you feel the same way my mum did, master?"
        # talk:22306506:"Do you think I'm beautiful, despite these looks?"
        assert t223006000_x77(text2=22306500, mode4=1)
    else:
        """State 14"""
        # talk:22306000:"Did I just hear my mum speaking?"
        # talk:22306001:"Thank you very much."
        # talk:22306002:"Mum was always the only one who said I was beautiful."
        # talk:22306003:"And now, my dear lord let me hear her voice."
        # talk:22306004:"Please, if I may dream, just once..."
        # talk:22306005:"Do you feel the same way my mum did, m'lord?"
        # talk:22306006:"Do you think I'm beautiful, despite these looks?"
        assert t223006000_x77(text2=22306000, mode4=1)
    """State 1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:22231004:"That's right"
    AddTalkListData(1, 22231004, -1)
    # action:22231005:"Not at all"
    AddTalkListData(2, 22231005, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    """State 9"""
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 10"""
    if GetTalkListEntryResult() == 1:
        """State 7"""
        if not GetEventFlag(1039519206):
            """State 13"""
            # talk:22306600:"<sob>"
            # talk:22306601:"Master, kind master..."
            # talk:22306602:"I, Boc the seamster, am forever in your service."
            assert t223006000_x76(text3=22306600, flag9=1039409260, mode5=1)
            """State 4"""
            Label('L0')
            SetEventFlag(1039409259, FlagState.On)
        else:
            """State 15"""
            # talk:22306100:"<sob>"
            # talk:22306101:"M'lord, my dear lord..."
            # talk:22306102:"I, Boc the seamster, am forever in your service."
            # talk:22306103:"May the throne of Elden Lord be yours."
            assert t223006000_x76(text3=22306100, flag9=1039409260, mode5=1)
            Goto('L0')
    elif GetTalkListEntryResult() == 2:
        """State 8"""
        if not GetEventFlag(1039519206):
            """State 12"""
            # talk:22306700:"No, why on earth would you..."
            # talk:22306701:"It was silly of me to ask. Please, forget that I did."
            # talk:22306702:"But I beg, don't renounce me for my appearance."
            # talk:22306703:"One day, I'll look every bit the servant."
            assert t223006000_x77(text2=22306700, mode4=1)
            Goto('L0')
        else:
            """State 16"""
            # talk:22306200:"No, why on earth would you..."
            # talk:22306201:"It was silly of me to ask. Please, forget that I did."
            # talk:22306202:"But I beg, don't renounce me for my appearance."
            # talk:22306203:"One day, I'll look every bit the servant."
            assert t223006000_x77(text2=22306200, mode4=1)
            Goto('L0')
    else:
        """State 5"""
        pass
    """State 17"""
    return 0

def t223006000_x39():
    """State 0,1"""
    if not GetEventFlag(1039519206):
        """State 2"""
        # talk:22306600:"<sob>"
        # talk:22306601:"Master, kind master..."
        # talk:22306602:"I, Boc the seamster, am forever in your service."
        assert t223006000_x76(text3=22306600, flag9=1039409260, mode5=1)
    else:
        """State 3"""
        # talk:22306100:"<sob>"
        # talk:22306101:"M'lord, my dear lord..."
        # talk:22306102:"I, Boc the seamster, am forever in your service."
        # talk:22306103:"May the throne of Elden Lord be yours."
        assert t223006000_x76(text3=22306100, flag9=1039409260, mode5=1)
    """State 4"""
    return 0

def t223006000_x40():
    """State 0,1"""
    if not GetEventFlag(1043372731):
        """State 2,5"""
        SetEventFlag(1043372731, FlagState.On)
        """State 7"""
        if not GetEventFlag(1039519206):
            """State 9"""
            # talk:22381000:"Ow!"
            # talk:22381001:"M-master?"
            # talk:22381002:"Is something wrong?"
            # talk:22381003:"It's me! Boc, the seamster!"
            assert t223006000_x78(text1=22381000, mode3=1)
        else:
            """State 11"""
            # talk:22382000:"Ow!"
            # talk:22382001:"M-m'lord?"
            # talk:22382002:"Is something wrong?"
            # talk:22382003:"It's me! Boc, the seamster!"
            assert t223006000_x78(text1=22382000, mode3=1)
    elif not GetEventFlag(1043372738):
        """State 3,6"""
        SetEventFlag(1043372738, FlagState.On)
        """State 8"""
        if not GetEventFlag(1039519206):
            """State 10"""
            # talk:22381100:"Master, what's happened..."
            # talk:22381101:"Did I do something wrong?"
            # talk:22381102:"Or is it just...because I'm ugly?"
            assert t223006000_x78(text1=22381100, mode3=1)
        else:
            """State 12"""
            # talk:22382100:"M'lord, what's happened..."
            # talk:22382101:"Did I do something wrong?"
            # talk:22382102:"Or is it just...because I'm ugly?"
            assert t223006000_x78(text1=22382100, mode3=1)
    else:
        """State 4"""
        pass
    """State 13"""
    return 0

def t223006000_x41():
    """State 0,1"""
    # protector:460100:Elden Lord Armor
    # protector:470100:Radahn's Lion Armor
    # protector:480100:Lord of Blood's Robe
    # protector:760100:Maliketh's Armor
    # protector:770100:Malenia's Armor
    if (ComparePlayerInventoryNumber(ItemType.Protector, 460100, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Protector,
        470100, CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Protector, 480100,
        CompareType.GreaterOrEqual, 1, False) or ComparePlayerInventoryNumber(ItemType.Protector, 760100, CompareType.GreaterOrEqual,
        1, False) or ComparePlayerInventoryNumber(ItemType.Protector, 770100, CompareType.GreaterOrEqual, 1, False)):
        """State 2"""
        SetEventFlag(1036489211, FlagState.On)
        """State 3"""
        return 0
    else:
        """State 4"""
        return 1

def t223006000_x42():
    """State 0,1"""
    SetEventFlag(11109315, FlagState.On)
    """State 2"""
    # talk:22311000:"..."
    assert t223006000_x77(text2=22311000, mode4=1)
    """State 3"""
    return 0

def t223006000_x43():
    """State 0,1"""
    if not GetEventFlag(11109308) and not GetEventFlag(9116):
        """State 3"""
        SetEventFlag(11109307, FlagState.On)
        """State 4"""
        return 0
    else:
        """State 2,5"""
        return 1

def t223006000_x44():
    """State 0,1"""
    if not GetEventFlag(1039519206):
        """State 2"""
        # talk:22304500:"Master, did you see it?"
        # talk:22304501:"Th-the Erdtree?"
        # talk:22304502:"I, oh, I don't really have the words for this..."
        # talk:22304503:"But I was so...so dazzled, I felt something stir, in my breast."
        # talk:22304504:"The Erdtree is waiting for you, master."
        # talk:22304505:"I know it, I do. I feel it in my bones."
        assert t223006000_x76(text3=22304500, flag9=11109308, mode5=1)
    else:
        """State 3"""
        # talk:22304600:"M'lord, did you see it?"
        # talk:22304601:"Th-the Erdtree?"
        # talk:22304602:"I, oh, I don't really have the words for this..."
        # talk:22304603:"But I was so...so dazzled, I felt something stir, in my breast."
        # talk:22304604:"The Erdtree is waiting for you, m'lord."
        # talk:22304605:"I know it, I do. I feel it in my bones."
        # talk:22304606:"O please, take the throne of Elden Lord."
        assert t223006000_x76(text3=22304600, flag9=11109308, mode5=1)
    """State 4"""
    return 0

def t223006000_x45():
    """State 0,1"""
    if GetEventFlag(1039519208):
        """State 3"""
        assert t223006000_x17()
    elif GetEventFlag(1039519207):
        """State 2"""
        assert t223006000_x33()
    """State 4"""
    return 0

def t223006000_x46(actionbutton1=_, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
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
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t223006000_x47():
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

def t223006000_x48():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t223006000_x49(lot1=102710):
    """State 0,1"""
    # lot:102710:Mushroom
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t223006000_x50(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t223006000_x66()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t223006000_x47()
    else:
        """State 4,7"""
        call = t223006000_x80()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t223006000_x47()
    """State 9"""
    return 0

def t223006000_x51():
    """State 0,1"""
    assert t223006000_x47()
    """State 2"""
    return 0

def t223006000_x52(flag1=3943, flag2=3941, flag3=3942, val1=5, val2=10, val3=12, val4=50, val5=50, actionbutton1=6280,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t223006000_x69(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t223006000_x68()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t223006000_x53(val1=5, val2=10, val3=12, val4=50, val5=50, actionbutton1=6280, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t223006000_x56(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t223006000_x60(val1=val1, z1=z1)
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
            call = t223006000_x62(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t223006000_x73() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t223006000_x58(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t223006000_x54(val2=10, val3=12):
    """State 0,1"""
    call = t223006000_x64(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t223006000_x50(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t223006000_x55(flag1=3943, val2=10, val3=12):
    """State 0,8"""
    assert t223006000_x82()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t223006000_x67()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t223006000_x47()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t223006000_x56(actionbutton1=6280, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t223006000_x57(machine1=2000, val7=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t223006000_x46(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t223006000_x57(machine1=_, val7=_):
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

def t223006000_x58(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t223006000_x47()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t223006000_x59()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t223006000_x74()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t223006000_x59():
    """State 0,1"""
    assert t223006000_x57(machine1=1101, val7=1101)
    """State 2"""
    return 0

def t223006000_x60(val1=5, z1=1):
    """State 0,2"""
    assert t223006000_x70()
    """State 1"""
    call = t223006000_x61()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t223006000_x72()
    """State 4"""
    return 0

def t223006000_x61():
    """State 0,1"""
    assert t223006000_x57(machine1=1000, val7=1000)
    """State 2"""
    return 0

def t223006000_x62(val5=50):
    """State 0,1"""
    call = t223006000_x63()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t223006000_x73()
    """State 3"""
    return 0

def t223006000_x63():
    """State 0,1"""
    assert t223006000_x57(machine1=1100, val7=1100)
    """State 2"""
    return 0

def t223006000_x64(val2=10, val3=12):
    """State 0,5"""
    assert t223006000_x82()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t223006000_x65()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t223006000_x75()
    """Unused"""
    """State 6"""
    return 0

def t223006000_x65():
    """State 0,2"""
    call = t223006000_x57(machine1=1102, val7=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t223006000_x66():
    """State 0,1"""
    assert t223006000_x57(machine1=1001, val7=1001)
    """State 2"""
    return 0

def t223006000_x67():
    """State 0,1"""
    assert t223006000_x57(machine1=1103, val7=1103)
    """State 2"""
    return 0

def t223006000_x68():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t223006000_x69(flag1=3943, flag2=3941, flag3=3942, val1=5, val2=10, val3=12, val4=50, val5=50, actionbutton1=6280,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t223006000_x53(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t223006000_x55(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t223006000_x54(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t223006000_x81() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t223006000_x70():
    """State 0,1"""
    assert t223006000_x71()
    """State 2"""
    return 0

def t223006000_x71():
    """State 0,1"""
    assert t223006000_x57(machine1=1104, val7=1104)
    """State 2"""
    return 0

def t223006000_x72():
    """State 0,1"""
    call = t223006000_x57(machine1=1201, val7=1201)
    if call.Get() == 1:
        """State 2"""
        assert t223006000_x51()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t223006000_x73():
    """State 0,1"""
    call = t223006000_x57(machine1=1300, val7=1300)
    if call.Get() == 1:
        """State 2"""
        assert t223006000_x51()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t223006000_x74():
    """State 0,1"""
    call = t223006000_x57(machine1=1301, val7=1301)
    if call.Get() == 1:
        """State 2"""
        assert t223006000_x51()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t223006000_x75():
    """State 0,1"""
    call = t223006000_x57(machine1=1302, val7=1302)
    if call.Get() == 1:
        """State 2"""
        assert t223006000_x51()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t223006000_x76(text3=_, flag9=_, mode5=1):
    """State 0,5"""
    assert t223006000_x48() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text3, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode5 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 6"""
    return 0

def t223006000_x77(text2=_, mode4=1):
    """State 0,4"""
    assert t223006000_x48() and CheckSpecificPersonTalkHasEnded(0)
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

def t223006000_x78(text1=_, mode3=1):
    """State 0,4"""
    assert t223006000_x79() and CheckSpecificPersonTalkHasEnded(0)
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

def t223006000_x79():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t223006000_x80():
    """State 0,1"""
    assert t223006000_x57(machine1=1002, val7=1002)
    """State 2"""
    return 0

def t223006000_x81():
    """State 0,1"""
    assert t223006000_x47()
    """State 2"""
    return 0

def t223006000_x82():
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

