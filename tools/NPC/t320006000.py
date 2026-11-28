# -*- coding: utf-8 -*-
def t320006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t320006000_x28(flag1=3703, flag2=3701, flag3=3702, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    def WhilePaused():
        GiveSpEffectToSelf(9620)
    Quit()

def t320006000_1000():
    """State 0,2,3"""
    assert t320006000_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t320006000_1101():
    """State 0,2,3"""
    assert t320006000_x1()
    """State 1"""
    EndMachine(1101)
    Quit()

def t320006000_2000():
    """State 0,2,3"""
    assert t320006000_x2(z5=10, z6=12)
    """State 1"""
    EndMachine(2000)
    Quit()

def t320006000_x0():
    """State 0,1"""
    if GetEventFlag(3705):
        """State 3"""
        def WhilePaused():
            RequestAnimationIf(not GetEventFlag(1041389412) or GetEventFlag(1041389409), 90300, -1)
        assert t320006000_x3()
    elif GetEventFlag(3707):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90310, -1)
        assert t320006000_x4()
    elif GetEventFlag(3708):
        """State 5"""
        def WhilePaused():
            RequestAnimation(90315, -1)
        assert t320006000_x5()
    elif GetEventFlag(3709):
        """State 6"""
        def WhilePaused():
            RequestAnimationIf(GetEventFlag(11109279), 90315, -1)
            RequestAnimationIf(not GetEventFlag(11109279) or GetEventFlag(1041382735), 90315, -1)
        assert t320006000_x16()
    else:
        """State 2"""
        pass
    """State 7"""
    return 0

def t320006000_x1():
    """State 0,4"""
    if not GetEventFlag(1041382731):
        """State 2,9"""
        # talk:32080000:"You're willing to make me a chrysalid?"
        # talk:32080001:"Ah, but I'm still a milksop craven..."
        # talk:32080002:"I can't even govern myself to step beyond the bounds of this ward..."
        # talk:32080003:"Please. You're only wasting your strength."
        assert t320006000_x54(text1=32080000, mode3=1)
        """State 1"""
        SetEventFlag(1041382731, FlagState.On)
        assert CheckSpecificPersonTalkHasEnded(0)
    elif not GetEventFlag(1041382732):
        """State 5,10"""
        # talk:32080300:"I know how you must feel."
        # talk:32080301:"But please, I'm not ready."
        # talk:32080302:"Or are you like me? You're so far out of your mind with fear..."
        # talk:32080303:"You've divested yourself of all reason?"
        assert t320006000_x54(text1=32080300, mode3=1)
        """State 6"""
        SetEventFlag(1041382732, FlagState.On)
        assert CheckSpecificPersonTalkHasEnded(0)
    elif not GetEventFlag(1041382733):
        """State 7,11"""
        # talk:32080500:"Please, stop."
        # talk:32080501:"Even if you persist, your fear will not abate."
        assert t320006000_x54(text1=32080500, mode3=1)
        """State 8"""
        SetEventFlag(1041382733, FlagState.On)
        assert CheckSpecificPersonTalkHasEnded(0)
    else:
        """State 3"""
        pass
    """State 12"""
    return 0

def t320006000_x2(z5=10, z6=12):
    """State 0,1"""
    if GetEventFlag(3705) or GetEventFlag(3707):
        """State 8"""
        if not GetEventFlag(1041389412):
            while True:
                """State 9"""
                # actionbutton:6000:"Talk"
                call = t320006000_x22(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                                      flag4=6000)
                if call.Done():
                    break
                elif GetEventFlag(1041382736) and not GetEventFlag(1041382731):
                    """State 11"""
                    # talk:32080000:"You're willing to make me a chrysalid?"
                    # talk:32080001:"Ah, but I'm still a milksop craven..."
                    # talk:32080002:"I can't even govern myself to step beyond the bounds of this ward..."
                    # talk:32080003:"Please. You're only wasting your strength."
                    assert t320006000_x53(text2=32080000, flag9=1041382731, mode4=1)
                    """State 2"""
                    assert GetEventFlag(1041382731)
                    """State 5"""
                    Label('L0')
                    """State 6"""
                    if not GetEventFlag(1041389412):
                        pass
                    else:
                        """State 7"""
                        SetEventFlag(1041389409, FlagState.On)
                elif GetEventFlag(1041382737) and not GetEventFlag(1041382732):
                    """State 12"""
                    # talk:32080300:"I know how you must feel."
                    # talk:32080301:"But please, I'm not ready."
                    # talk:32080302:"Or are you like me? You're so far out of your mind with fear..."
                    # talk:32080303:"You've divested yourself of all reason?"
                    assert t320006000_x53(text2=32080300, flag9=1041382732, mode4=1)
                    """State 3"""
                    assert GetEventFlag(1041382732)
                    Goto('L0')
                elif GetEventFlag(1041382738) and not GetEventFlag(1041382733):
                    """State 13"""
                    # talk:32080500:"Please, stop."
                    # talk:32080501:"Even if you persist, your fear will not abate."
                    assert t320006000_x53(text2=32080500, flag9=1041382733, mode4=1)
                    """State 4"""
                    assert GetEventFlag(1041382733)
                    Goto('L0')
        else:
            """State 10"""
            Label('L1')
            # actionbutton:6500:"Talk"
            assert (t320006000_x22(actionbutton1=6500, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                    flag4=6000))
    else:
        Goto('L1')
    """State 14"""
    return 0

def t320006000_x3():
    """State 0,1"""
    if not GetEventFlag(1041389411):
        """State 3"""
        SetEventFlag(1041382735, FlagState.On)
        """State 4"""
        assert t320006000_x7()
    elif not GetEventFlag(1041389412):
        """State 5"""
        assert t320006000_x17()
        """State 2"""
        # goods:8171:Chrysalids' Memento
        if ComparePlayerInventoryNumber(ItemType.Goods, 8171, CompareType.GreaterOrEqual, 1, False) and not GetEventFlag(1041389412):
            """State 6"""
            assert t320006000_x12()
        else:
            pass
    else:
        """State 7"""
        SetEventFlag(1041389409, FlagState.On)
        assert t320006000_x11()
    """State 8"""
    return 0

def t320006000_x4():
    """State 0,3"""
    if GetEventFlag(11109255) and GetEventFlag(1041389412) and not GetEventFlag(11109258):
        """State 5"""
        assert t320006000_x18()
    else:
        """State 1"""
        if not GetEventFlag(11109256):
            """State 4"""
            assert t320006000_x13()
            """State 2"""
            if GetEventFlag(11109210):
                """State 6"""
                assert t320006000_x14()
            else:
                pass
        else:
            """State 7"""
            assert t320006000_x15()
    """State 8"""
    return 0

def t320006000_x5():
    """State 0,1"""
    assert t320006000_x8() and (CheckSpecificPersonTalkHasEnded(0) and not IsMenuOpen(MenuType.Bonfire))
    """State 2"""
    assert t320006000_x9()
    """State 3"""
    return 0

def t320006000_x6():
    """State 0,1"""
    if not GetEventFlag(11109275):
        """State 3"""
        # talk:32006000:"Take a look around. The Roundtable Hold is burned. Razed to the ground."
        # talk:32006001:"Don't worry, I don't blame you."
        # talk:32006002:"I'll continue spirit tuning just the same as before."
        # talk:32006003:"Which is why I need your help persuading Master Hewg to leave."
        # talk:32006004:"His roots are so knotted in this place."
        # talk:32006005:"He won't last much longer if he stays here..."
        # talk:32006006:"His shackles are broken. He's a free man, now."
        # talk:32006007:"It's high time he put the Roundtable behind him."
        assert t320006000_x52(text3=32006000, mode5=1)
        """State 2"""
        SetEventFlag(11109275, FlagState.On)
    else:
        """State 4"""
        # talk:32006100:"I see. You're here for some spirit tuning?"
        assert t320006000_x52(text3=32006100, mode5=1)
    """State 5"""
    assert t320006000_x10()
    """State 6"""
    return 0

def t320006000_x7():
    """State 0,1"""
    if not GetEventFlag(1041389406):
        """State 2,11"""
        # talk:32000100:"Everyone's...been grafted."
        # talk:32000101:"Everyone who came with me. They crossed the sea for me. They fought, for me."
        # talk:32000102:"Heh..."
        # talk:32000103:"Only to have their arms taken. Their legs taken. Even their heads...taken.\nTaken and stuck to the spider."
        # talk:32000104:"Did you know? If you're grafted by the spider, you become a chrysalid."
        # talk:32000105:"It's quite the lark, when you think about it."
        assert t320006000_x52(text3=32000100, mode5=1)
        """State 9"""
        if not GetEventFlag(60835):
            """State 8"""
            # gesture:93:Sitting Sideways
            AcquireGesture(93)
            SetEventFlag(60835, FlagState.On)
        else:
            """State 10"""
            pass
        """State 3"""
        SetEventFlag(1041389406, FlagState.On)
    elif not GetEventFlag(1041389407):
        """State 4,12"""
        # talk:32000200:"You're all on your own, are you?"
        # talk:32000201:"And heading to Stormveil Castle?"
        # talk:32000202:"Enticed by the one in the white mask, I suppose. Oh, you've come to be one with the spider?"
        # talk:32000203:"Well, that makes us two peas in a pod."
        # talk:32000204:"But I don't have your courage."
        # talk:32000205:"It's scary, you know. Having your arms cut off. Or legs. Or your head."
        # talk:32000206:"I want to be like everyone else, but I'm just too scared."
        # talk:32000207:"I'm nothing but a craven."
        assert t320006000_x52(text3=32000200, mode5=1)
        """State 5"""
        SetEventFlag(1041389407, FlagState.On)
    else:
        """State 6,13"""
        # talk:32000300:"Oh, I know."
        # talk:32000301:"Can you take this little one along with you?"
        assert t320006000_x52(text3=32000300, mode5=1)
        """State 7"""
        SetEventFlag(1041389411, FlagState.On)
        """State 14"""
        # lot:101900:Spirit Jellyfish Ashes
        assert t320006000_x25(lot1=101900)
        """State 15"""
        # talk:32000310:"The poor thing deserves someone braver than myself…"
        # talk:32000311:"And the spirits look rather fondly upon you."
        # talk:32000312:"It'll be glad of your company, I think, the little'un."
        assert t320006000_x52(text3=32000310, mode5=1)
    """State 16"""
    return 0

def t320006000_x8():
    """State 0,3"""
    SetEventFlag(1041382735, FlagState.On)
    """State 2"""
    if not GetEventFlag(11109265):
        """State 7"""
        # talk:32004000:"Good to see you again. Thank you very much!"
        # talk:32004001:"I have you to thank, don't I? For persuading Master Hewg?"
        # talk:32004002:"I can happily announce that he has taught me the noble toil of spirit tuning."
        # talk:32004003:"I'm as yet unsure of what I might be able to accomplish,"
        # talk:32004004:"but if I might be any help to you all, I'd certainly like to try."
        # talk:32004005:"And if there's any chance to ease the suffering of my dear men who were grafted..."
        # talk:32004006:"Well, I certainly must try."
        # talk:32004007:"Roderika the spirit tuner prentice. Pleased to make your acquaintance."
        assert t320006000_x52(text3=32004000, mode5=1)
        """State 5"""
        if not GetEventFlag(60835):
            """State 4"""
            # gesture:93:Sitting Sideways
            AcquireGesture(93)
            SetEventFlag(60835, FlagState.On)
        else:
            """State 6"""
            pass
        """State 1"""
        SetEventFlag(11109265, FlagState.On)
    else:
        """State 8"""
        # talk:32005000:"Greetings."
        # talk:32005001:"Are you here for spirit tuning?"
        assert t320006000_x52(text3=32005000, mode5=1)
    """State 9"""
    return 0

def t320006000_x9():
    """State 0,1"""
    ClearPreviousMenuSelection()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 24,28"""
        assert t320006000_x19()
        """State 29"""
        assert t320006000_x20()
        """State 3"""
        # action:23200000:"Spirit Tuning"
        AddTalkListData(1, 23200000, -1)
        # action:23200001:"Talk"
        AddTalkListDataIf(GetEventFlag(11109266) and not GetEventFlag(11109267), 2, 23200001, -1)
        # action:23200009:"Please"
        AddTalkListDataIf(not GetEventFlag(1041389411), 3, 23200009, -1)
        # action:23200004:"There's something you should know"
        AddTalkListDataIf(GetEventFlag(11109260), 50, 23200004, -1)
        # action:23200005:"There's something you should know"
        AddTalkListDataIf(GetEventFlag(11109261), 50, 23200005, -1)
        # action:23200006:"About the spirits' voices"
        AddTalkListDataIf(GetEventFlag(11109262), 50, 23200006, -1)
        # action:23200007:"Please take care"
        AddTalkListDataIf(GetEventFlag(11109264), 50, 23200007, -1)
        # action:23200008:"About the spirits' voices"
        AddTalkListDataIf(GetEventFlag(11109263), 50, 23200008, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6,16"""
            if GetEventFlag(11109266):
                pass
            else:
                """State 17"""
                SetEventFlag(1041389415, FlagState.On)
                assert GetEventFlag(1041389416)
                """State 18"""
                SetWorkValue(1, GetEventFlagValue(1041389417, 10))
                """State 22"""
                SetWorkValue(2, GetEventFlagValue(1041389427, 10))
            """State 9"""
            OpenBuddyUpgradeMenu()
            RecordPlayLog(23)
            assert not (CheckSpecificPersonMenuIsOpen(23, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 23"""
            if GetEventFlag(11109266):
                pass
            else:
                """State 19"""
                # goods:10903:Grave Glovewort [4]
                # goods:10913:Ghost Glovewort [4]
                if (ComparePlayerInventoryNumber(ItemType.Goods, 10903, CompareType.Equal, GetWorkValue(1), False)
                    and ComparePlayerInventoryNumber(ItemType.Goods, 10913, CompareType.Equal, GetWorkValue(2),
                    False)):
                    pass
                else:
                    """State 21"""
                    SetEventFlag(11109266, FlagState.On)
                """State 20"""
                SetEventFlag(1041389415, FlagState.Off)
                SetEventFlag(1041389416, FlagState.Off)
        elif GetTalkListEntryResult() == 2:
            """State 7,25"""
            # talk:32005100:"I feel like I'm really coming to grips with spirit tuning of late."
            # talk:32005101:"I can see how and why immortal essence exists as spirit under the Golden Order."
            # talk:32005102:"I can understand their yearnings, what they become drawn to..."
            # talk:32005103:"Master Hewg said it himself, actually, that I'm no mere prentice any longer."
            # talk:32005104:"Once again, I'm pleased to make your acquaintance. Roderika the certified spirit tuner."
            assert t320006000_x52(text3=32005100, mode5=1)
            """State 12"""
            if not GetEventFlag(60803):
                """State 11"""
                # gesture:3:Curtsy
                AcquireGesture(3)
                SetEventFlag(60803, FlagState.On)
            else:
                """State 13"""
                pass
            """State 10"""
            SetEventFlag(11109267, FlagState.On)
            assert CheckSpecificPersonTalkHasEnded(0) and not IsMenuOpen(MenuType.Bonfire)
        elif GetTalkListEntryResult() == 3:
            """State 14,26"""
            # talk:32005200:"I'd like to ask you a small favour."
            # talk:32005201:"Can you take this little one along with you?"
            # talk:32005202:"They can't be summoned here."
            # talk:32005203:"But the spirits look rather fondly upon you."
            # talk:32005204:"It'll be glad of your company, I think, the little'un."
            assert t320006000_x52(text3=32005200, mode5=1)
            """State 15"""
            SetEventFlag(1041389411, FlagState.On)
            """State 27"""
            # lot:101900:Spirit Jellyfish Ashes
            assert t320006000_x25(lot1=101900) and (CheckSpecificPersonTalkHasEnded(0) and not IsMenuOpen(MenuType.Bonfire))
        elif GetTalkListEntryResult() == 50:
            """State 30"""
            assert t320006000_x21() and CheckSpecificPersonTalkHasEnded(0)
        else:
            """State 8,31"""
            return 0

def t320006000_x10():
    """State 0,1"""
    ClearPreviousMenuSelection()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 3"""
        # action:23200000:"Spirit Tuning"
        AddTalkListData(1, 23200000, -1)
        # action:23200002:"About Hewg"
        AddTalkListDataIf(GetEventFlag(11109227) and not GetEventFlag(11109276), 2, 23200002, -1)
        # action:23200003:"What's happened to Hewg"
        AddTalkListDataIf(GetEventFlag(11109246) and not GetEventFlag(11109277), 3, 23200003, -1)
        # action:23200010:"Talk"
        AddTalkListDataIf(GetEventFlag(11109277) and not GetEventFlag(11109278), 4, 23200010, -1)
        # action:23200011:"Talk"
        AddTalkListDataIf(GetEventFlag(11109278) and not GetEventFlag(11109279), 5, 23200011, -1)
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6,12"""
            OpenBuddyUpgradeMenu()
            RecordPlayLog(23)
            assert not (CheckSpecificPersonMenuIsOpen(23, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 7,17"""
            # talk:32007000:"Oh, is that right..."
            # talk:32007001:"So Master Hewg won't listen to you, either."
            # talk:32007002:"You have my thanks, regardless."
            # talk:32007003:"I'll try and talk him round next time."
            # talk:32007004:"I know he was given this great entreaty;"
            # talk:32007005:"To craft a weapon which could slay a god. Though I can't help but think of it as a curse."
            # talk:32007006:"A fearsome curse, put on him by Queen Marika."
            # talk:32007007:"And if that's the case, I'm not sure there's anything we can do..."
            assert t320006000_x52(text3=32007000, mode5=1)
            """State 10"""
            SetEventFlag(11109276, FlagState.On)
            assert CheckSpecificPersonTalkHasEnded(0)
        elif GetTalkListEntryResult() == 3:
            """State 9,18"""
            # talk:32008000:"Ah. So it wasn't just me this happened to..."
            # talk:32008001:"To think he'd forget who you were, as well."
            # talk:32008002:"I knew he'd burn himself out, old Hewg."
            # talk:32008003:"I think we could talk him into leaving the Roundtable Hold, now."
            # talk:32008004:"But maybe it's better that we don't."
            # talk:32008005:"It's only proper that we respect his choice to stay."
            assert t320006000_x52(text3=32008000, mode5=1)
            """State 11"""
            SetEventFlag(11109277, FlagState.On)
            assert CheckSpecificPersonTalkHasEnded(0)
        elif GetTalkListEntryResult() == 4:
            """State 14,19"""
            # talk:32008100:"I'll remain with Hewg."
            # talk:32008101:"He made me who I am today."
            # talk:32008102:"I'd like to return the kindness, in whatever small way I can."
            assert t320006000_x52(text3=32008100, mode5=1)
            """State 13"""
            SetEventFlag(11109278, FlagState.On)
            assert CheckSpecificPersonTalkHasEnded(0)
        elif GetTalkListEntryResult() == 5:
            """State 15,20"""
            # talk:32008200:"Please, become Elden Lord."
            # talk:32008201:"Hewg was always saying that you were a Lord, to him."
            # talk:32008202:"So slay her, with the weapons he smithed."
            # talk:32008203:"Slay the god, Marika, who cursed us all."
            assert t320006000_x52(text3=32008200, mode5=1)
            """State 16"""
            SetEventFlag(11109279, FlagState.On)
            SetEventFlag(1041382735, FlagState.On)
            assert CheckSpecificPersonTalkHasEnded(0)
        else:
            """State 8,21"""
            return 0

def t320006000_x11():
    """State 0,2"""
    if not GetEventFlag(1041389413):
        """State 3"""
        # talk:32002000:"They all...believed in me."
        # talk:32002001:"They all thought I'd make something of myself. Me! Who can't do anything..."
        # talk:32002002:"I think I'll head to the Roundtable Hold."
        # talk:32002003:"Perhaps I'll find my purpose there."
        assert t320006000_x52(text3=32002000, mode5=1)
        """State 1"""
        SetEventFlag(1041389413, FlagState.On)
    else:
        """State 4"""
        # talk:32002100:"I think I'll head to the Roundtable Hold."
        # talk:32002101:"Perhaps I'll find my purpose there."
        assert t320006000_x52(text3=32002100, mode5=1)
    """State 5"""
    return 0

def t320006000_x12():
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:23201002:"Give Chrysalids' Memento"
    AddTalkListData(1, 23201002, -1)
    # action:20000009:"Leave"
    AddTalkListData(99, 20000009, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 7,5"""
        # goods:8171:Chrysalids' Memento
        PlayerEquipmentQuantityChange(ItemType.Goods, 8171, -1)
        """State 6"""
        SetEventFlag(1041389412, FlagState.On)
        """State 9"""
        # talk:32001300:"What's this?"
        # talk:32001301:"A keepsake? From my men?"
        # talk:32001302:"Oh, goodness me…"
        # talk:32001303:"I can't…"
        # talk:32001304:"..."
        assert t320006000_x52(text3=32001300, mode5=1)
    else:
        """State 8"""
        pass
    """State 10"""
    return 0

def t320006000_x13():
    """State 0,5"""
    if not GetEventFlag(11109255):
        """State 7"""
        SetEventFlag(1041382735, FlagState.On)
        """State 1"""
        if GetEventFlag(1041389406):
            """State 2,9"""
            # talk:32003000:"Greetings. Nice to see you again."
            # talk:32003001:"My name is Roderika. I should have told you sooner."
            # talk:32003002:"Isn't this place impressive, though?"
            # talk:32003003:"The Roundtable Hold, covert quarters of the Two Fingers, and gathering place of champions who vie to become Elden Lord."
            # talk:32003004:"I never knew the guidance bestowed upon us Tarnished had such fantastic roots."
            # talk:32003005:"Although, it's all a bit much for me, in truth."
            # talk:32003006:"I'm still looking for my own purpose."
            assert t320006000_x52(text3=32003000, mode5=1)
        else:
            """State 3,10"""
            # talk:32003400:"A pleasure to meet you."
            # talk:32003401:"My name is Roderika. I'm a recent arrival."
            # talk:32003402:"Isn't this place impressive?"
            # talk:32003403:"The Roundtable Hold, covert quarters of the Two Fingers, and gathering place of champions who vie to become Elden Lord."
            # talk:32003404:"I never knew the guidance bestowed upon us Tarnished had such fantastic roots."
            # talk:32003405:"Although, it's all a bit much for me, in truth."
            # talk:32003406:"I'm still looking for my own purpose."
            assert t320006000_x52(text3=32003400, mode5=1)
        """State 4"""
        SetEventFlag(11109255, FlagState.On)
    else:
        """State 6"""
        if GetEventFlag(1041382735):
            """State 11"""
            # talk:32003500:"It's all a bit much for me, in truth."
            # talk:32003501:"I'm still looking for my own purpose."
            assert t320006000_x52(text3=32003500, mode5=1)
        else:
            """State 12"""
            # talk:32003600:"A pleasure to see you."
            # talk:32003601:"Thank goodness you're safe."
            # talk:32003602:"I'm still looking for my own purpose."
            # talk:32003603:"It's not easy, by any means, but it's what I must do."
            assert t320006000_x52(text3=32003600, mode5=1)
        """State 8"""
        SetEventFlag(1041382735, FlagState.On)
    """State 13"""
    return 0

def t320006000_x14():
    """State 0,1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:23201003:"Tell her what the blacksmith said"
    AddTalkListDataIf(GetEventFlag(11109210), 1, 23201003, -1)
    # action:23201004:"Don't tell her"
    AddTalkListData(2, 23201004, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,7"""
        SetEventFlag(11109256, FlagState.On)
        """State 8"""
        # talk:32003200:"You're telling me I possess some kind of gift?"
        # talk:32003201:"I don't believe you. But..."
        # talk:32003202:"If I do have this talent, and goodness knows it would be my first..."
        # talk:32003203:"I suppose I should try to hone it. Shouldn't I?"
        # talk:32003204:"I'll ask Master Hewg to teach me."
        # talk:32003205:"Certainly, he does appear intimidating, and holds no love for us Tarnished..."
        # talk:32003206:"But I know he's trapped here, at the Roundtable Hold... So..."
        # talk:32003207:"I can tell. He's a gentle soul, underneath it all."
        assert t320006000_x52(text3=32003200, mode5=1)
    else:
        """State 6"""
        pass
    """State 9"""
    return 0

def t320006000_x15():
    """State 0,1"""
    # talk:32003700:"If I do have a talent for spirit tuning, and goodness knows that would be a surprise…"
    # talk:32003701:"I suppose I should try to hone it. Shouldn't I?"
    # talk:32003702:"I'll ask Master Hewg to teach me."
    assert t320006000_x52(text3=32003700, mode5=1)
    """State 2"""
    return 0

def t320006000_x16():
    """State 0,1"""
    assert t320006000_x6()
    """State 2"""
    return 0

def t320006000_x17():
    """State 0,1"""
    if GetEventFlag(1041382735) or not GetEventFlag(1041389408):
        """State 3"""
        # talk:32000500:"It was a pleasure to see you."
        # talk:32000501:"Oh, can you pass on a message for me, if you see the little chrysalids in Stormveil Castle?"
        # talk:32000502:"Tell them I love them. And that despite my craven heart, I'm sure I'll be joining their club soon enough."
        # talk:32000503:"I'm finally getting the hang of this whole "pain" thing, you know."
        assert t320006000_x52(text3=32000500, mode5=1)
        """State 2"""
        SetEventFlag(1041389408, FlagState.On)
    else:
        """State 4"""
        # talk:32001400:"A pleasure to see you."
        # talk:32001401:"Did you give the little chrysalids the message?"
        # talk:32001402:"That I love them. And that despite my craven heart, I'm sure I'll be joining their club soon enough."
        assert t320006000_x52(text3=32001400, mode5=1)
    """State 5"""
    return 0

def t320006000_x18():
    """State 0,2"""
    # talk:32003300:"Oh, and…"
    # talk:32003301:"Please, allow to me to express my thanks."
    # talk:32003302:"For giving me that keepsake from my men."
    # talk:32003303:"It was as if I was frozen with self-pity. I failed them at every turn."
    # talk:32003304:"You have my gratitude. Please, take this."
    assert t320006000_x52(text3=32003300, mode5=1)
    """State 1"""
    SetEventFlag(11109258, FlagState.On)
    """State 3"""
    # lot:101910:Golden Seed
    assert t320006000_x25(lot1=101910)
    """State 4"""
    return 0

def t320006000_x19():
    """State 0,1"""
    SetEventFlag(11109260, FlagState.Off)
    SetEventFlag(11109261, FlagState.Off)
    SetEventFlag(11109262, FlagState.Off)
    SetEventFlag(11109263, FlagState.Off)
    SetEventFlag(11109264, FlagState.Off)
    """State 2"""
    return 0

def t320006000_x20():
    """State 0,1"""
    if GetEventFlag(3063) and not GetEventFlag(11109268):
        """State 2"""
        SetEventFlag(11109260, FlagState.On)
    elif GetEventFlag(11109268) and not GetEventFlag(35009306):
        """State 3"""
        SetEventFlag(11109261, FlagState.On)
    elif GetEventFlag(11109268) and GetEventFlag(4247) and not GetEventFlag(11109270):
        """State 4"""
        SetEventFlag(11109262, FlagState.On)
    elif GetEventFlag(11109268) and GetEventFlag(4248) and not GetEventFlag(11109272):
        """State 6"""
        SetEventFlag(11109264, FlagState.On)
    elif GetEventFlag(11109272) and GetEventFlag(4249) and not GetEventFlag(11109271):
        """State 5"""
        SetEventFlag(11109263, FlagState.On)
    else:
        """State 7"""
        pass
    """State 8"""
    return 0

def t320006000_x21():
    """State 0,1"""
    if GetEventFlag(11109260):
        """State 8"""
        # talk:32005300:"I need to warn you about something."
        # talk:32005301:"A little while ago someone started lurking in the wing on the opposite side of the roundtable."
        # talk:32005302:"And I can hear, from all the way over there..."
        # talk:32005303:"The howling and wailing of spirits in fear of a curse. I can even hear the repulsive, twisted malison itself..."
        # talk:32005304:"A plethora of spirits in an unceasing cacophony..."
        # talk:32005305:"I can't even imagine. How much suffering, inflicted to who knows how many souls..."
        # talk:32005306:"Not even the grafting caused anything like this to happen..."
        # talk:32005307:"You should keep your distance."
        # talk:32005308:"I know you're strong, but please..."
        assert t320006000_x52(text3=32005300, mode5=1)
        """State 3"""
        SetEventFlag(11109268, FlagState.On)
    elif GetEventFlag(11109261):
        """State 9"""
        # talk:32005400:"I can hear it from across the wing, past the roundtable..."
        # talk:32005401:"The howling and wailing of spirits in fear of the curse. I can even hear the repulsive, twisted malison itself..."
        # talk:32005402:"You should keep your distance."
        # talk:32005403:"I know you're strong, but please..."
        assert t320006000_x52(text3=32005400, mode5=1)
        """State 4"""
        SetEventFlag(11109269, FlagState.On)
    elif GetEventFlag(11109262):
        """State 11"""
        # talk:32005500:"I can't hear them any more; the voices of the spirits cowering from the curse..."
        # talk:32005501:"I suppose the Dung Eater must have left the Roundtable."
        # talk:32005502:"I just pray nothing ill comes of this."
        assert t320006000_x52(text3=32005500, mode5=1)
        """State 5"""
        SetEventFlag(11109270, FlagState.On)
    elif GetEventFlag(11109264):
        """State 10"""
        # talk:32005600:"Be on your guard, I beg you."
        # talk:32005601:"He's back. The Dung Eater. Again."
        # talk:32005602:"I can hear them; the spirits as they howl and lament in fear of the curse."
        # talk:32005603:"And worse than ever, the reverberations of the twisted malison itself."
        # talk:32005604:"But after all this time, I've started to grasp it now."
        # talk:32005605:"I can hear, in the malison, another fearsome Order."
        assert t320006000_x52(text3=32005600, mode5=1)
        """State 7"""
        SetEventFlag(11109272, FlagState.On)
    elif GetEventFlag(11109263):
        """State 12"""
        # talk:32005700:"The voices of the tormented spirits are silent again..."
        # talk:32005701:"But it isn't like last time."
        # talk:32005702:"I'm almost certain...the spirits have escaped their confinement."
        # talk:32005703:"Did you...have anything to do with it, I wonder?"
        assert t320006000_x52(text3=32005700, mode5=1)
        """State 6"""
        SetEventFlag(11109271, FlagState.On)
    else:
        """State 2"""
        pass
    """State 13"""
    return 0

def t320006000_x22(actionbutton1=_, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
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

def t320006000_x23():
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

def t320006000_x24():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t320006000_x25(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t320006000_x26(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t320006000_x42()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t320006000_x23()
    else:
        """State 4,7"""
        call = t320006000_x56()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t320006000_x23()
    """State 9"""
    return 0

def t320006000_x27():
    """State 0,1"""
    assert t320006000_x23()
    """State 2"""
    return 0

def t320006000_x28(flag1=3703, flag2=3701, flag3=3702, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t320006000_x45(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t320006000_x44()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t320006000_x29(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t320006000_x32(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t320006000_x36(val1=val1, z1=z1)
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
            call = t320006000_x38(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t320006000_x49() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t320006000_x34(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t320006000_x30(val2=10, val3=12):
    """State 0,1"""
    call = t320006000_x40(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t320006000_x26(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t320006000_x31(flag1=3703, val2=10, val3=12):
    """State 0,8"""
    assert t320006000_x58()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t320006000_x43()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t320006000_x23()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t320006000_x32(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t320006000_x33(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t320006000_x22(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t320006000_x33(machine1=_, val6=_):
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

def t320006000_x34(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t320006000_x23()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t320006000_x35()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t320006000_x50()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t320006000_x35():
    """State 0,1"""
    assert t320006000_x33(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t320006000_x36(val1=5, z1=1):
    """State 0,2"""
    assert t320006000_x46()
    """State 1"""
    call = t320006000_x37()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t320006000_x48()
    """State 4"""
    return 0

def t320006000_x37():
    """State 0,1"""
    assert t320006000_x33(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t320006000_x38(val5=12):
    """State 0,1"""
    call = t320006000_x39()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t320006000_x49()
    """State 3"""
    return 0

def t320006000_x39():
    """State 0,1"""
    assert t320006000_x33(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t320006000_x40(val2=10, val3=12):
    """State 0,5"""
    assert t320006000_x58()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t320006000_x41()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t320006000_x51()
    """Unused"""
    """State 6"""
    return 0

def t320006000_x41():
    """State 0,2"""
    call = t320006000_x33(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t320006000_x42():
    """State 0,1"""
    assert t320006000_x33(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t320006000_x43():
    """State 0,1"""
    assert t320006000_x33(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t320006000_x44():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t320006000_x45(flag1=3703, flag2=3701, flag3=3702, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t320006000_x29(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t320006000_x31(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t320006000_x30(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t320006000_x57() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t320006000_x46():
    """State 0,1"""
    assert t320006000_x47()
    """State 2"""
    return 0

def t320006000_x47():
    """State 0,1"""
    assert t320006000_x33(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t320006000_x48():
    """State 0,1"""
    call = t320006000_x33(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t320006000_x27()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t320006000_x49():
    """State 0,1"""
    call = t320006000_x33(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t320006000_x27()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t320006000_x50():
    """State 0,1"""
    call = t320006000_x33(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t320006000_x27()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t320006000_x51():
    """State 0,1"""
    call = t320006000_x33(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t320006000_x27()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t320006000_x52(text3=_, mode5=1):
    """State 0,4"""
    assert t320006000_x24() and CheckSpecificPersonTalkHasEnded(0)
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

def t320006000_x53(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t320006000_x55() and CheckSpecificPersonTalkHasEnded(0)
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

def t320006000_x54(text1=_, mode3=1):
    """State 0,4"""
    assert t320006000_x55() and CheckSpecificPersonTalkHasEnded(0)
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

def t320006000_x55():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t320006000_x56():
    """State 0,1"""
    assert t320006000_x33(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t320006000_x57():
    """State 0,1"""
    assert t320006000_x23()
    """State 2"""
    return 0

def t320006000_x58():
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

