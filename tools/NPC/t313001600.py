# -*- coding: utf-8 -*-
def t313001600_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t313001600_x34(flag1=3423, flag2=3421, flag3=3422, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    def WhilePaused():
        GiveSpEffectToSelfIf(GetEventFlag(3428) and not GetEventFlag(16009315) and GetWorkValue(0) == 0, 9620)
    Quit()

def t313001600_1000():
    """State 0,2,3"""
    assert t313001600_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t313001600_1103():
    """State 0,2,3"""
    assert t313001600_x1()
    """State 1"""
    EndMachine(1103)
    Quit()

def t313001600_2000():
    """State 0,2,3"""
    assert t313001600_x2(val6=10, z5=12)
    """State 1"""
    EndMachine(2000)
    Quit()

def t313001600_x0():
    """State 0,1"""
    if GetEventFlag(3425):
        """State 3"""
        def ExitPause():
            SetEventFlagIf(GetEventFlag(1037422701), 1037422709, FlagState.On)
        assert t313001600_x3()
    elif GetEventFlag(3426):
        """State 4"""
        def ExitPause():
            SetEventFlagIf(GetEventFlag(1038512701), 1038512705, FlagState.On)
        assert t313001600_x11()
    elif GetEventFlag(3427):
        """State 7"""
        assert t313001600_x17()
    elif GetEventFlag(3428):
        """State 5"""
        assert t313001600_x12()
    elif GetEventFlag(3429):
        """State 6"""
        assert t313001600_x13()
    elif GetEventFlag(3430):
        """State 8"""
        assert t313001600_x21()
    else:
        """State 2"""
        pass
    """State 9"""
    return 0

def t313001600_x1():
    """State 0,1"""
    if GetEventFlag(3429):
        """State 2,4"""
        # talk:31305100:"Agh..."
        # talk:31305101:"Thank you... My champion..."
        # talk:31305102:"Mother..."
        assert t313001600_x59(text1=31305100, mode3=1)
    else:
        """State 3"""
        pass
    """State 5"""
    return 0

def t313001600_x2(val6=10, z5=12):
    """State 0"""
    while True:
        """State 3"""
        if GetEventFlag(3425):
            """State 2,6"""
            call = t313001600_x7(val6=val6, z5=z5)
            if call.Done():
                break
            elif not GetEventFlag(3425):
                pass
        elif GetEventFlag(3426):
            """State 4,7"""
            call = t313001600_x22(val6=val6, z5=z5)
            if call.Done():
                break
            elif not GetEventFlag(3426):
                pass
        else:
            """State 1,5"""
            # actionbutton:6000:"Talk"
            call = t313001600_x28(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                                  flag4=6000)
            if call.Done():
                break
            elif GetEventFlag(3425) or GetEventFlag(3426):
                pass
    """State 8"""
    return 0

def t313001600_x3():
    """State 0,1"""
    if not GetEventFlag(1037429209):
        """State 2,5"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t313001600_x14()
    elif not GetEventFlag(1037429210):
        """State 3,6"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t313001600_x15()
    else:
        """State 4,7"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t313001600_x16()
    """State 8"""
    return 0

def t313001600_x4():
    """State 0,2"""
    if not GetEventFlag(1038519206):
        """State 1,12"""
        # talk:31301200:"I've been waiting for you."
        # talk:31301201:"I knew you had the stuff of champions."
        # talk:31301202:"I hereby invite you to the Volcano Manor."
        # talk:31301203:"Take my hand, and have audience with my mistress."
        assert t313001600_x58(text2=31301200, mode4=1)
    else:
        """State 3,13"""
        # talk:31301500:"Are you ready, then?"
        # talk:31301501:"I hereby invite you to the Volcano Manor."
        # talk:31301502:"Take my hand, and have audience with my mistress."
        assert t313001600_x58(text2=31301500, mode4=1)
    """State 4"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 5"""
    # action:23131002:"Take Rya's hand"
    AddTalkListData(1, 23131002, -1)
    # action:23131003:"Refuse Rya's hand"
    AddTalkListData(2, 23131003, -1)
    """State 6"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 7"""
    if GetTalkListEntryResult() == 1:
        """State 8,14"""
        # talk:31301600:"Give me your hand."
        # talk:31301601:"I will pray. That you follow the same path as Lady Tanith."
        assert t313001600_x58(text2=31301600, mode4=1)
        """State 16"""
        assert t313001600_x26()
    elif GetTalkListEntryResult() == 2:
        """State 9,15"""
        # talk:31301400:"Very well."
        # talk:31301401:"Speak to me again once you are ready."
        # talk:31301402:"You will find me here."
        assert t313001600_x58(text2=31301400, mode4=1)
        """State 11"""
        SetEventFlag(1038519206, FlagState.On)
    else:
        """State 10"""
        pass
    """State 17"""
    return 0

def t313001600_x5():
    """State 0,1"""
    if not GetEventFlag(16009318):
        """State 2"""
        if not GetEventFlag(16009315):
            """State 4,8"""
            SetWorkValue(0, 1)
            # talk:31303200:"Um, oh, it's you."
            # talk:31303201:"Forgive me. My mind never ceases to churn of late."
            # talk:31303202:"Hmm, well..."
            # talk:31303203:"I know I can trust you..."
            # talk:31303204:"I saw something, slithering in the pitch black of night."
            # talk:31303205:"It entered the room next to this one, and never came out."
            # talk:31303206:"If I'm not mistaken,"
            # talk:31303207:"it took the form of a serpent, just like me..."
            # talk:31303208:"Does the Volcano Manor hide some secret,"
            # talk:31303209:"that Lady Tanith has kept from me?"
            # talk:31303210:"I realise that I shouldn't impose but,"
            # talk:31303211:"if you discover anything, would you please share?"
            assert t313001600_x58(text2=31303200, mode4=1)
        else:
            """State 5,9"""
            # talk:31303300:"The serpent that lurked in the shadows that night..."
            # talk:31303301:"It entered the room next to this one, and never came out."
            # talk:31303302:"Perhaps the manor yet holds some secrets."
            # talk:31303303:"If you discover anything, would you please share?"
            assert t313001600_x58(text2=31303300, mode4=1)
        """State 12"""
        assert t313001600_x8()
    else:
        """State 3"""
        if not GetEventFlag(16009319):
            """State 6,10"""
            # talk:31304100:"Lady Tanith, my own mother, has deceived me..."
            # talk:31304101:"Was I not..."
            # talk:31304102:"born by the grace of a king?"
            assert t313001600_x58(text2=31304100, mode4=1)
            """State 13"""
            assert t313001600_x9()
        else:
            """State 7,11"""
            # talk:31304200:"I want to know. How I was born, and met Lady Tanith."
            # talk:31304201:"One day, I hope to call her mother once again, this time from the bottom of my heart."
            assert t313001600_x58(text2=31304200, mode4=1)
    """State 14"""
    return 0

def t313001600_x6():
    """State 0,1"""
    if GetEventFlag(16009327):
        """State 2,15"""
        assert t313001600_x24()
    elif not GetEventFlag(16000800) or GetEventFlag(16002715) or not GetEventFlag(16009326):
        """State 3"""
        if not GetEventFlag(16009326):
            """State 5,9"""
            # talk:31305000:"Oh, it's you..."
            # talk:31305001:"I'm afraid... there is something I must tell you."
            # talk:31305002:"I was an unwanted child. Born not of grace, but of a hideous ritual."
            # talk:31305003:"Something that can never be accepted, not by men, nor serpents."
            # talk:31305004:"Even Lady Tanith shouldn't accept me."
            # talk:31305005:"I know that you have done so much for me."
            # talk:31305006:"But I wish to ask one last kindness."
            # talk:31305007:"Kill me, please."
            # talk:31305008:"I thought that I feared nothing. But this..."
            # talk:31305009:"Free me from this accursed frame."
            assert t313001600_x58(text2=31305000, mode4=1)
        else:
            """State 6,10"""
            # talk:31306000:"I know that you have done so much for me."
            # talk:31306001:"But I wish to ask one last kindness."
            # talk:31306002:"Kill me, please."
            # talk:31306003:"I thought that I feared nothing. But this..."
            # talk:31306004:"Free me from this accursed frame."
            assert t313001600_x58(text2=31306000, mode4=1)
        """State 13"""
        assert t313001600_x10(flag9=16009326, flag10=16002715)
    else:
        """State 4"""
        if not GetEventFlag(16009328):
            """State 7,11"""
            # talk:31306100:"You're not willing to kill me, are you."
            # talk:31306101:"Hah..."
            # talk:31306102:"You've always been so kind. And uncompromising."
            assert t313001600_x58(text2=31306100, mode4=1)
        else:
            """State 8,12"""
            # talk:31306200:"I suppose I knew in my heart of hearts."
            # talk:31306201:"How kind, and uncompromising, you always were."
            assert t313001600_x58(text2=31306200, mode4=1)
        """State 14"""
        assert t313001600_x10(flag9=16009328, flag10=16009328)
    """State 16"""
    return 0

def t313001600_x7(val6=10, z5=12):
    """State 0"""
    while True:
        """State 13"""
        # actionbutton:6000:"Talk"
        call = t313001600_x28(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                              flag4=6000)
        if call.Done():
            break
        elif (not GetEventFlag(1037429209) and not GetEventFlag(1037429207) and not GetEventFlag(1037422703) and
              GetDistanceToPlayer() < 27):
            """State 1,3"""
            SetEventFlag(1037422703, FlagState.On)
            SetEventFlag(1037429205, FlagState.On)
            """State 14"""
            # talk:31300100:"Hello... Hello..."
            # talk:31300101:"Please... Over here..."
            call = t313001600_x59(text1=31300100, mode3=1)
            def WhilePaused():
                GiveSpEffectToSelf(9625)
            if call.Done() and (GetDistanceToPlayer() < 5 or CheckSpecificPersonTalkHasEnded(0)):
                continue
            elif GetDistanceToPlayer() > 29:
                pass
        elif (not GetEventFlag(1037429209) and not GetEventFlag(1037429207) and GetEventFlag(1037422704) and not
              GetEventFlag(1037422705) and GetDistanceToPlayer() < 27):
            """State 2,4"""
            SetEventFlag(1037422705, FlagState.On)
            """State 15"""
            # talk:31300200:"Hello... Hello..."
            # talk:31300201:"Right over here..."
            call = t313001600_x59(text1=31300200, mode3=1)
            def WhilePaused():
                GiveSpEffectToSelf(9625)
            if call.Done() and (GetDistanceToPlayer() < 5 or CheckSpecificPersonTalkHasEnded(0)):
                continue
            elif GetDistanceToPlayer() > 29:
                pass
        elif (GetEventFlag(1037422702) and not GetEventFlag(1037422701) and GetDistanceToPlayer() < val6 and not
              GetEventFlag(1037422708)):
            """State 5,6"""
            SetEventFlag(1037422703, FlagState.On)
            SetEventFlag(1037422705, FlagState.On)
            """State 7"""
            SetEventFlag(1037422701, FlagState.On)
            """State 16"""
            # talk:31380000:"Please, stop, Brave Tarnished."
            # talk:31380001:"You will only tire by striking this barrier."
            def ExitPause():
                SetEventFlag(1037422720, FlagState.On)
            assert t313001600_x59(text1=31380000, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
            """State 12"""
            Label('L0')
            assert GetEventFlag(1037422708) or (GetEventFlag(1037422706) and not GetEventFlag(1037422707))
            continue
        elif (GetEventFlag(1037422706) and not GetEventFlag(1037422707) and GetDistanceToPlayer() < val6 and not
              GetEventFlag(1037422708)):
            """State 8,9"""
            SetEventFlag(1037422707, FlagState.On)
            """State 17"""
            # talk:31380100:"Besides, I am no foe of yours."
            # talk:31380101:"Please, think this over."
            def ExitPause():
                SetEventFlag(1037422721, FlagState.On)
            assert t313001600_x59(text1=31380100, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
            Goto('L0')
        elif GetEventFlag(1037422708) and not GetEventFlag(1037422709) and GetDistanceToPlayer() < val6:
            """State 10,11"""
            SetEventFlag(1037422709, FlagState.On)
            """State 18"""
            # talk:31380200:"I see that you have reconsidered."
            # talk:31380201:"Thank goodness."
            assert t313001600_x59(text1=31380200, mode3=1)
            continue
        """State 19"""
        assert t313001600_x29()
    """State 20"""
    return 0

def t313001600_x8():
    """State 0,1"""
    if GetEventFlag(16009316):
        """State 2,3"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 4"""
        # action:23131004:"Tell her of the dark side of Volcano Manor"
        AddTalkListData(1, 23131004, -1)
        # action:23131005:"Don't tell her"
        AddTalkListData(2, 23131005, -1)
        """State 5"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 8"""
        if GetTalkListEntryResult() == 1:
            """State 6,12"""
            # talk:31303400:"Really..."
            # talk:31303401:"Oh, so there was a secret after all..."
            # talk:31303402:"Oh my..."
            # talk:31303403:"Lady Tanith, my own mother, has deceived me..."
            # talk:31303404:"Was I not..."
            # talk:31303405:"born by the grace of a king?"
            assert t313001600_x58(text2=31303400, mode4=1)
            """State 9"""
            SetEventFlag(16009318, -1)
            """State 11"""
            SetEventFlag(16009315, FlagState.On)
            """State 13"""
            assert t313001600_x9()
        else:
            """State 7"""
            Label('L0')
            """State 10"""
            SetEventFlag(16009315, FlagState.On)
    else:
        Goto('L0')
    """State 14"""
    return 0

def t313001600_x9():
    """State 0,1"""
    # goods:8129:Serpent's Amnion
    if ComparePlayerInventoryNumber(ItemType.Goods, 8129, CompareType.GreaterOrEqual, 1, False):
        """State 2,4"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 5"""
        # action:23131006:"Give Serpent's Amnion"
        AddTalkListData(1, 23131006, -1)
        # action:23131007:"Don't give it"
        AddTalkListData(2, 23131007, -1)
        """State 6"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 7"""
        if GetTalkListEntryResult() == 1:
            """State 8,10"""
            # goods:8129:Serpent's Amnion
            PlayerEquipmentQuantityChange(ItemType.Goods, 8129, -1)
            """State 11"""
            SetEventFlag(16009319, FlagState.On)
            """State 12"""
            # talk:31304000:"Hmm, what is this?"
            # talk:31304001:"I remember this scent, distinctly."
            # talk:31304002:"..."
            # talk:31304003:"Funny, isn't it."
            # talk:31304004:"I am certain of it. I was born inside this."
            # talk:31304005:"It's a part of my birth mother."
            # talk:31304006:"You have my gratitude."
            # talk:31304007:"Thanks to you, I am no longer afraid."
            # talk:31304008:"I want to know. How I was born, and met Lady Tanith."
            # talk:31304009:"One day, I hope to call her mother once again, this time from the bottom of my heart."
            assert t313001600_x58(text2=31304000, mode4=1)
        else:
            """State 9"""
            pass
    else:
        """State 3"""
        pass
    """State 13"""
    return 0

def t313001600_x10(flag9=_, flag10=_):
    """State 0,10"""
    # goods:8128:Tonic of Forgetfulness
    if ComparePlayerInventoryNumber(ItemType.Goods, 8128, CompareType.GreaterOrEqual, 1, False):
        """State 11,1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 2"""
        # action:23131009:"Give Tonic of Forgetfulness"
        AddTalkListData(1, 23131009, -1)
        # action:23131012:"Don't give it"
        AddTalkListData(2, 23131012, -1)
        """State 3"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 6,15"""
            # talk:31305200:"I'm to drink this, then?"
            # talk:31305201:"Yes, of course. You always were very kind."
            assert t313001600_x58(text2=31305200, mode4=1)
            """State 8"""
            SetEventFlag(16009327, FlagState.On)
            """State 7"""
            # goods:8128:Tonic of Forgetfulness
            PlayerEquipmentQuantityChange(ItemType.Goods, 8128, -1)
            """State 13"""
            def WhilePaused():
                RequestAnimation(90205, -1)
            assert GetCurrentStateElapsedTime() > 5
            """State 16"""
            # talk:31305205:"..."
            # talk:31305206:"Ahh... How delightfully sweet..."
            # talk:31305207:"And yet..."
            assert t313001600_x58(text2=31305205, mode4=1)
            """State 12"""
            SetEventFlag(16009329, FlagState.On)
        else:
            """State 5"""
            Label('L0')
            """State 9"""
            SetEventFlag(flag9, FlagState.On)
            """State 14"""
            SetEventFlag(flag10, FlagState.On)
    else:
        Goto('L0')
    """State 17"""
    return 0

def t313001600_x11():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90300, -1)
    assert t313001600_x4()
    """State 2"""
    return 0

def t313001600_x12():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90300, -1)
    def ExitPause():
        SetWorkValueIf(not GetEventFlag(16009315), 0, 0)
    assert t313001600_x5()
    """State 2"""
    return 0

def t313001600_x13():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90305, -1)
    assert t313001600_x6()
    """State 2"""
    return 0

def t313001600_x14():
    """State 0,1"""
    if not GetEventFlag(1037429207):
        """State 2,14"""
        # talk:31300300:"Hello."
        # talk:31300301:"It's rather chilly here, isn't it?"
        # talk:31300302:"My mistress sent me off on an errand..."
        # talk:31300303:"But I was accosted by a ruffian, and now I'm in a bind."
        # talk:31300304:"Could I ask you lend a hand, perhaps?"
        # talk:31300305:"That thug made off with a precious necklace. I need someone to retrieve it."
        # talk:31300306:"Only... He, too, is Tarnished."
        # talk:31300307:"If you've any qualms confronting your own, I shall find another..."
        assert t313001600_x58(text2=31300300, mode4=1)
    else:
        """State 3,15"""
        # talk:31300600:"Have you had a change of heart?"
        assert t313001600_x58(text2=31300600, mode4=1)
    """State 4"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 5"""
    # action:23131000:"Hear the request"
    AddTalkListData(1, 23131000, -1)
    # action:23131001:"Refuse"
    AddTalkListData(2, 23131001, -1)
    """State 6"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 7"""
    if GetTalkListEntryResult() == 1:
        """State 8,16"""
        # talk:31300400:"Ohh, thank you dearly."
        # talk:31300401:"What a blessing that we've met like this."
        # talk:31300402:"The thug should be resting at an abandoned home down the way..."
        # talk:31300403:"Please, I must have the necklace back."
        assert t313001600_x58(text2=31300400, mode4=1)
        """State 11"""
        SetEventFlag(1037429209, FlagState.On)
        """State 13"""
        Label('L0')
        SetUpdateDistance(17)
    elif GetTalkListEntryResult() == 2:
        """State 9,17"""
        # talk:31300500:"Yes, I see. Most unfortunate, but I'll have to make do."
        # talk:31300501:"I know that some Tarnished balk at the thought of harming their own."
        # talk:31300502:"But if you should change your mind, do not hesitate to speak to me again."
        assert t313001600_x58(text2=31300500, mode4=1)
        """State 12"""
        SetEventFlag(1037429207, FlagState.On)
        Goto('L0')
    else:
        """State 10"""
        pass
    """State 18"""
    return 0

def t313001600_x15():
    """State 0,12"""
    # talk:31300700:"The thug should be resting at an abandoned home down the way..."
    # talk:31300701:"Please, I must have the necklace back."
    assert t313001600_x58(text2=31300700, mode4=1)
    """State 9"""
    # goods:8136:Rya's Necklace
    if ComparePlayerInventoryNumber(ItemType.Goods, 8136, CompareType.GreaterOrEqual, 1, False):
        """State 10,1"""
        ClearTalkListData()
        ClearPreviousMenuSelection()
        """State 2"""
        # eventflag:400300:shop:100150:Rya's Necklace
        # action:23131010:"Give Rya's Necklace"
        AddTalkListDataIf(GetEventFlag(400300), 1, 23131010, -1)
        # action:23131011:"Don't give it"
        AddTalkListData(2, 23131011, -1)
        """State 3"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 5,13"""
            # talk:31301000:"Oh, yes, that is my missing necklace."
            # talk:31301001:"Thank you kindly. I am in your debt."
            # talk:31301002:"Did I forget to announce myself?"
            # talk:31301003:"I am Rya, in the service of Lady Tanith of the Volcano Manor."
            # talk:31301004:"I seek stalwart Tarnished who might join our house."
            # talk:31301005:"You are very brave yourself. Not only a steady hand,"
            # talk:31301006:"but a steady heart, merciless, even to your own kind."
            # talk:31301007:"Such strength is precisely what my mistress seeks."
            # talk:31301008:"Please, take this."
            assert t313001600_x58(text2=31301000, mode4=1)
            """State 7"""
            SetEventFlag(1037429210, FlagState.On)
            """State 8"""
            # goods:8136:Rya's Necklace
            PlayerEquipmentQuantityChange(ItemType.Goods, 8136, -1)
            """State 14"""
            # lot:100900:Volcano Manor Invitation
            assert t313001600_x31(lot1=100900)
            """State 15"""
            # talk:31301010:"Brave Tarnished, seek the Altus Plateau, the realm of the Erdtree."
            # talk:31301011:"Most Tarnished are doomed to wander the outskirts of the Lands Between, peering wistfully at the towering Erdtree..."
            # talk:31301012:"But you are no ordinary Tarnished. And once that is proven,"
            # talk:31301013:"the Volcano Manor will fully extend its invitation. To fight, amongst a family of champions."
            assert t313001600_x58(text2=31301010, mode4=1)
        else:
            """State 6"""
            pass
    else:
        """State 11"""
        pass
    """State 16"""
    return 0

def t313001600_x16():
    """State 0,1"""
    if not GetEventFlag(1037429211):
        """State 2,5"""
        # talk:31301100:"Ohh, and... One more thing, only for you..."
        # talk:31301101:"This land of Liurnia is connected to the Altus Plateau by the Grand Lift of Dectus, beyond the High Road."
        # talk:31301102:"But the lift has been defunct for an age, meaning there's no simple means of passage."
        # talk:31301103:"Instead, you must seek the old ruins in the cliff."
        # talk:31301104:"At the base of the valley near the Grand Lift, there's an old tunnel."
        # talk:31301105:"It was excavated from both ends, linking Liurnia to the Altus Plateau."
        # talk:31301106:"I have faith in you. A champion, through and through."
        # talk:31301107:"I do hope that we can meet again."
        assert t313001600_x58(text2=31301100, mode4=1)
        """State 4"""
        SetEventFlag(1037429211, FlagState.On)
    else:
        """State 3,6"""
        # talk:31302400:"Seek the old ruins in the cliff."
        # talk:31302401:"At the base of the valley near the Grand Lift, there's an old tunnel."
        # talk:31302402:"It was excavated from both ends, linking Liurnia to the Altus Plateau."
        # talk:31302403:"I have faith in you. A champion, through and through."
        # talk:31302404:"I do hope that we can meet again."
        assert t313001600_x58(text2=31302400, mode4=1)
    """State 7"""
    return 0

def t313001600_x17():
    """State 0,1"""
    if DoesSelfHaveSpEffect(9829):
        """State 2,4"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t313001600_x18()
    else:
        """State 3,5"""
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t313001600_x19()
    """State 6"""
    return 0

def t313001600_x18():
    """State 0,1"""
    if GetEventFlag(16009308) and not GetEventFlag(16002710):
        """State 2,5"""
        assert t313001600_x19()
    elif GetEventFlag(16009305) and GetEventFlagValue(16009260, 3) > 1:
        """State 3,6"""
        assert t313001600_x23()
    else:
        """State 4,7"""
        assert t313001600_x20()
    """State 8"""
    return 0

def t313001600_x19():
    """State 0,1"""
    if not GetEventFlag(16009306):
        """State 2,8"""
        # talk:31302100:"Brave Tarnished, what is your business here?"
        # talk:31302101:"I'm afraid this is not a guest room."
        # talk:31302102:"What's that peculiar look upon your face?"
        # talk:31302103:"<gasp>"
        # talk:31302104:"Goodness, am I still a serpent?"
        # talk:31302105:"Oh, how dreadful..."
        # talk:31302106:"How dreadful indeed..."
        # talk:31302107:"Forgive my distress."
        # talk:31302108:"I ought to be thanking you for treating me as usual, despite this appearance."
        # talk:31302109:"Brave Tarnished."
        # talk:31302110:"This is my true form. My real name is Zorayas."
        # talk:31302111:"Please forgive the deception."
        # talk:31302112:"Do understand. This duplicity is my own doing."
        # talk:31302113:"Lady Tanith speaks no falsehoods, and the Volcano Manor is just as it seems."
        assert t313001600_x58(text2=31302100, mode4=1)
        """State 5"""
        SetEventFlag(16009306, FlagState.On)
        """State 6"""
        SetEventFlag(16002711, FlagState.On)
    elif not GetEventFlag(16009307):
        """State 3,9"""
        # talk:31302200:"Lady Tanith is my mother."
        # talk:31302201:"I am told I was born by the grace of a glorious king."
        # talk:31302202:"That my mother cherishes this form I inhabit."
        # talk:31302203:"I am proud of what I am."
        # talk:31302204:"But people are cruel. If they saw my true form, they wouldn't speak to me."
        # talk:31302205:"And so I assume a guise when seeking new recruits."
        # talk:31302206:"But you are not like the rest."
        assert t313001600_x58(text2=31302200, mode4=1)
        """State 7"""
        SetEventFlag(16009307, FlagState.On)
    else:
        """State 4,10"""
        # talk:31302300:"My serpentine form, and the name Zorayas,"
        # talk:31302301:"were secrets known only to Lady Tanith and I."
        # talk:31302302:"Now I share the secrets with you, as well."
        # talk:31302303:"Please keep them safe from anyone else."
        assert t313001600_x58(text2=31302300, mode4=1)
    """State 11"""
    return 0

def t313001600_x20():
    """State 0,1"""
    if GetEventFlag(1038519205) and not GetEventFlag(16009305):
        """State 2,8"""
        # talk:31303000:"Hello again. Brave Tarnished."
        # talk:31303001:"As a scout, I am pleased to see you again here at the Volcano Manor."
        # talk:31303002:"Under Lady Tanith's guidance, may you tread the path of valour."
        assert t313001600_x58(text2=31303000, mode4=1)
        """State 6"""
        Label('L0')
        SetEventFlag(16009305, FlagState.On)
    elif GetEventFlag(1037429210) and not GetEventFlag(16009305):
        """State 3,9"""
        # talk:31303500:"Hello again. Brave Tarnished."
        # talk:31303501:"It is a shame that I did not beckon you here with my own hand,"
        # talk:31303502:"but I am pleased that we meet again, here at the Volcano Manor."
        # talk:31303503:"Under Lady Tanith's guidance, may you tread the path of valour."
        assert t313001600_x58(text2=31303500, mode4=1)
        Goto('L0')
    elif (GetEventFlag(1037429207) or GetEventFlag(1037429209)) and not GetEventFlag(16009305):
        """State 4,10"""
        # talk:31303600:"Hello again. Brave Tarnished."
        # talk:31303601:"Do you remember me? I am Rya. We spoke once in Liurnia."
        # talk:31303602:"I am pleased that we meet again, here at the Volcano Manor."
        # talk:31303603:"Under Lady Tanith's guidance, may you tread the path of valour."
        assert t313001600_x58(text2=31303600, mode4=1)
        Goto('L0')
    elif not GetEventFlag(16009305):
        """State 5,11"""
        # talk:31303700:"A pleasure to meet you. Brave Tarnished."
        # talk:31303701:"I am Rya, the scout. Very pleased to welcome you to the Volcano Manor."
        # talk:31303702:"Under Lady Tanith's guidance, may you tread the path of valour."
        assert t313001600_x58(text2=31303700, mode4=1)
        Goto('L0')
    else:
        """State 7,12"""
        # talk:31303800:"Brave Tarnished."
        # talk:31303801:"Under Lady Tanith's guidance, may you tread the path of valour."
        assert t313001600_x58(text2=31303800, mode4=1)
    """State 13"""
    return 0

def t313001600_x21():
    """State 0,1"""
    if not GetEventFlag(16009335):
        """State 2,5"""
        # talk:31307100:"Oh, it's you."
        # talk:31307101:"Heaven knows what happened here,"
        # talk:31307102:"but Lady Tanith, and all the Tarnished champions, are gone."
        # talk:31307103:"It feels rather quiet without them."
        # talk:31307104:"But with you here, things will be just fine."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t313001600_x58(text2=31307100, mode4=1)
        """State 4"""
        SetEventFlag(16009335, FlagState.On)
    else:
        """State 3,6"""
        # talk:31307200:"I await Lady Tanith."
        # talk:31307201:"I am her daughter, born by the grace of a great king."
        # talk:31307202:"I do not wish to burden her, or cause concern."
        # talk:31307203:"Brave Tarnished. Do tread the path of valour."
        # talk:31307204:"I'm certain that this is what Lady Tanith wishes."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t313001600_x58(text2=31307200, mode4=1)
    """State 7"""
    return 0

def t313001600_x22(val6=10, z5=12):
    """State 0"""
    while True:
        """State 8"""
        # actionbutton:6000:"Talk"
        call = t313001600_x28(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                              flag4=6000)
        if call.Done():
            break
        elif (GetEventFlag(1038512700) and not GetEventFlag(1038512701) and GetDistanceToPlayer() < val6 and not
              GetEventFlag(1038512704)):
            """State 1,2"""
            SetEventFlag(1038512701, FlagState.On)
            """State 9"""
            # talk:31380000:"Please, stop, Brave Tarnished."
            # talk:31380001:"You will only tire by striking this barrier."
            def ExitPause():
                SetEventFlag(1038512706, FlagState.On)
            assert t313001600_x59(text1=31380000, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
        elif (GetEventFlag(1038512702) and not GetEventFlag(1038512703) and GetDistanceToPlayer() < val6 and not
              GetEventFlag(1038512704)):
            """State 3,4"""
            SetEventFlag(1038512703, FlagState.On)
            """State 10"""
            # talk:31380100:"Besides, I am no foe of yours."
            # talk:31380101:"Please, think this over."
            def ExitPause():
                SetEventFlag(1038512707, FlagState.On)
            assert t313001600_x59(text1=31380100, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
        elif GetEventFlag(1038512704) and not GetEventFlag(1038512705) and GetDistanceToPlayer() < val6:
            """State 5,6"""
            SetEventFlag(1038512705, FlagState.On)
            """State 11"""
            # talk:31380200:"I see that you have reconsidered."
            # talk:31380201:"Thank goodness."
            assert t313001600_x59(text1=31380200, mode3=1)
            continue
        """State 7"""
        assert GetEventFlag(1038512704) or (GetEventFlag(1038512702) and not GetEventFlag(1038512703))
    """State 12"""
    return 0

def t313001600_x23():
    """State 0,1"""
    if not GetEventFlag(16009308):
        """State 2,6"""
        # talk:31303100:"Have you ever..."
        # talk:31303101:"heard any strange sounds here at the manor?"
        # talk:31303102:"Something beyond the walls, like breathing, or slithering scales..."
        # talk:31303103:"Oh fie, what am I saying?"
        # talk:31303104:"It just isn't possible. I must be tired."
        assert t313001600_x58(text2=31303100, mode4=1)
        """State 4"""
        SetEventFlag(16009308, FlagState.On)
        """State 5"""
        SetEventFlag(16002710, FlagState.On)
    else:
        """State 3,7"""
        # talk:31303900:"Sometimes I hear strange sounds beyond the walls."
        # talk:31303901:"Like breathing, or slithering scales."
        # talk:31303902:"Oh, perhaps I'm just feeling tired."
        assert t313001600_x58(text2=31303900, mode4=1)
    """State 8"""
    return 0

def t313001600_x24():
    """State 0,1"""
    if not GetEventFlag(16009329):
        """State 2,5"""
        # talk:31305206:"Ahh... How delightfully sweet..."
        # talk:31305207:"And yet..."
        assert t313001600_x58(text2=31305206, mode4=1)
        """State 4"""
        SetEventFlag(16009329, FlagState.On)
    else:
        """State 3,6"""
        # talk:31307000:"..."
        assert t313001600_x58(text2=31307000, mode4=1)
    """State 7"""
    return 0

def t313001600_x25(flag17=_, flag18=_):
    """State 0,2"""
    assert GetEventFlag(flag17) and GetEventFlag(flag18)
    """State 3"""
    assert GetCurrentStateElapsedTime() > 6
    """State 1"""
    SetEventFlag(1038519205, FlagState.On)
    """State 4"""
    return 0

def t313001600_x26():
    """State 0,1"""
    if GetEventFlag(1038519207):
        """State 2,4"""
        assert t313001600_x27(flag15=1038512725, flag16=1038512728, flag17=1038512726, flag18=1038512729)
    else:
        """State 3,5"""
        assert t313001600_x27(flag15=1038502705, flag16=1038502708, flag17=1038502706, flag18=1038502709)
    """State 6"""
    return 0

def t313001600_x27(flag15=_, flag16=_, flag17=_, flag18=_):
    """State 0,1"""
    SetEventFlag(flag15, FlagState.On)
    SetEventFlag(flag16, FlagState.On)
    def ExitPause():
        SetEventFlag(flag15, FlagState.Off)
        SetEventFlag(flag16, FlagState.Off)
    assert t313001600_x25(flag17=flag17, flag18=flag18) or (not GetEventFlag(flag15) or not GetEventFlag(flag16))
    """State 2"""
    return 0

def t313001600_x28(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag4=6000):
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

def t313001600_x29():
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

def t313001600_x30():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t313001600_x31(lot1=100900):
    """State 0,1"""
    # lot:100900:Volcano Manor Invitation
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t313001600_x32(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t313001600_x48()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t313001600_x29()
    else:
        """State 4,7"""
        call = t313001600_x61()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t313001600_x29()
    """State 9"""
    return 0

def t313001600_x33():
    """State 0,1"""
    assert t313001600_x29()
    """State 2"""
    return 0

def t313001600_x34(flag1=3423, flag2=3421, flag3=3422, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t313001600_x51(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t313001600_x50()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t313001600_x35(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t313001600_x38(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t313001600_x42(val1=val1, z1=z1)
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
            call = t313001600_x44(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t313001600_x55() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t313001600_x40(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t313001600_x36(val2=10, val3=12):
    """State 0,1"""
    call = t313001600_x46(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t313001600_x32(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t313001600_x37(flag1=3423, val2=10, val3=12):
    """State 0,8"""
    assert t313001600_x63()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t313001600_x49()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t313001600_x29()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t313001600_x38(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t313001600_x39(machine1=2000, val7=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t313001600_x28(actionbutton1=actionbutton1, flag5=flag5, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t313001600_x39(machine1=_, val7=_):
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

def t313001600_x40(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t313001600_x29()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t313001600_x41()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t313001600_x56()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t313001600_x41():
    """State 0,1"""
    assert t313001600_x39(machine1=1101, val7=1101)
    """State 2"""
    return 0

def t313001600_x42(val1=5, z1=1):
    """State 0,2"""
    assert t313001600_x52()
    """State 1"""
    call = t313001600_x43()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t313001600_x54()
    """State 4"""
    return 0

def t313001600_x43():
    """State 0,1"""
    assert t313001600_x39(machine1=1000, val7=1000)
    """State 2"""
    return 0

def t313001600_x44(val5=12):
    """State 0,1"""
    call = t313001600_x45()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t313001600_x55()
    """State 3"""
    return 0

def t313001600_x45():
    """State 0,1"""
    assert t313001600_x39(machine1=1100, val7=1100)
    """State 2"""
    return 0

def t313001600_x46(val2=10, val3=12):
    """State 0,5"""
    assert t313001600_x63()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t313001600_x47()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t313001600_x57()
    """Unused"""
    """State 6"""
    return 0

def t313001600_x47():
    """State 0,2"""
    call = t313001600_x39(machine1=1102, val7=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t313001600_x48():
    """State 0,1"""
    assert t313001600_x39(machine1=1001, val7=1001)
    """State 2"""
    return 0

def t313001600_x49():
    """State 0,1"""
    assert t313001600_x39(machine1=1103, val7=1103)
    """State 2"""
    return 0

def t313001600_x50():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t313001600_x51(flag1=3423, flag2=3421, flag3=3422, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t313001600_x35(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t313001600_x37(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t313001600_x36(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t313001600_x62() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t313001600_x52():
    """State 0,1"""
    assert t313001600_x53()
    """State 2"""
    return 0

def t313001600_x53():
    """State 0,1"""
    assert t313001600_x39(machine1=1104, val7=1104)
    """State 2"""
    return 0

def t313001600_x54():
    """State 0,1"""
    call = t313001600_x39(machine1=1201, val7=1201)
    if call.Get() == 1:
        """State 2"""
        assert t313001600_x33()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t313001600_x55():
    """State 0,1"""
    call = t313001600_x39(machine1=1300, val7=1300)
    if call.Get() == 1:
        """State 2"""
        assert t313001600_x33()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t313001600_x56():
    """State 0,1"""
    call = t313001600_x39(machine1=1301, val7=1301)
    if call.Get() == 1:
        """State 2"""
        assert t313001600_x33()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t313001600_x57():
    """State 0,1"""
    call = t313001600_x39(machine1=1302, val7=1302)
    if call.Get() == 1:
        """State 2"""
        assert t313001600_x33()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t313001600_x58(text2=_, mode4=1):
    """State 0,4"""
    assert t313001600_x30() and CheckSpecificPersonTalkHasEnded(0)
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

def t313001600_x59(text1=_, mode3=1):
    """State 0,4"""
    assert t313001600_x60() and CheckSpecificPersonTalkHasEnded(0)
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

def t313001600_x60():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t313001600_x61():
    """State 0,1"""
    assert t313001600_x39(machine1=1002, val7=1002)
    """State 2"""
    return 0

def t313001600_x62():
    """State 0,1"""
    assert t313001600_x29()
    """State 2"""
    return 0

def t313001600_x63():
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

