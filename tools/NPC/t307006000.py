# -*- coding: utf-8 -*-
def t307006000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t307006000_x46(flag1=3563, flag2=3561, flag3=3562, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    Quit()

def t307006000_1000():
    """State 0,2,3"""
    assert t307006000_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t307006000_1101():
    """State 0,2,3"""
    assert t307006000_x1()
    """State 1"""
    EndMachine(1101)
    Quit()

def t307006000_1102():
    """State 0,2,3"""
    t307006000_x2()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t307006000_2000():
    """State 0,2,3"""
    assert t307006000_x3()
    """State 1"""
    EndMachine(2000)
    Quit()

def t307006000_x0():
    """State 0,1"""
    if GetEventFlag(3567):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        def ExitPause():
            SetEventFlag(1034502726, FlagState.Off)
        assert t307006000_x4()
    elif GetEventFlag(3568):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        def ExitPause():
            SetEventFlag(1034502726, FlagState.Off)
        assert t307006000_x5()
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t307006000_x1():
    """State 0,1"""
    assert t307006000_x35(flag9=1034502720, flag10=1034502721)
    """State 2"""
    return 0

def t307006000_x2():
    """State 0,1"""
    if not GetEventFlag(1034509302) and not GetEventFlag(1034502723):
        """State 4"""
        SetEventFlag(1034502722, FlagState.On)
        # talk:30780200:"You incorrigible lout."
        # talk:30780201:"Don't you dare waltz back here ever again."
        def WhilePaused():
            RequestAnimation(90300, -1)
        def ExitPause():
            SetEventFlag(1034502722, FlagState.Off)
        assert t307006000_x73(text2=30780200, flag9=1034509302, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        Quit()
    else:
        """State 2"""
        Quit()
    """Unused"""
    """State 5"""
    return 0

def t307006000_x3():
    """State 0,1,2"""
    # actionbutton:6000:"Talk"
    assert (t307006000_x40(actionbutton1=6000, flag5=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000,
            flag4=6000))
    """State 3"""
    return 0

def t307006000_x4():
    """State 0,1"""
    if GetEventFlag(1034509312):
        """State 2"""
        # goods:8164:Seluvis's Potion
        if ComparePlayerInventoryNumber(ItemType.Goods, 8164, CompareType.Equal, 0, False) or GetEventFlag(1034509313):
            """State 3"""
            if GetEventFlag(1034509313):
                """State 4"""
                if GetEventFlag(1034509335):
                    """State 7"""
                    assert t307006000_x13()
                else:
                    """State 8"""
                    assert t307006000_x12()
            else:
                """State 6"""
                # talk:30703000:"Ahh, so you made Nepheli drink the potion?"
                # talk:30703001:"Well done. You are a touch more useful than I had thought."
                # talk:30703002:"Very well. Then you shall have your gift."
                # talk:30703003:"Knowledge of the sorcerous arts, under the tutelage of the great Preceptor Seluvis."
                # talk:30703004:"I doubt much of it will lay within the grasp of a mere Tarnished, but..."
                # talk:30703005:"If you put your mind to it, perhaps you won't embarrass our Lady."
                assert t307006000_x71(text3=30703000, flag11=1034509313, mode5=1)
        else:
            """State 9"""
            assert t307006000_x36()
    else:
        """State 5"""
        assert t307006000_x6()
    """State 10"""
    return 0

def t307006000_x5():
    """State 0,1"""
    if not GetEventFlag(1034509316):
        """State 7"""
        assert t307006000_x39()
        """State 2"""
        # talk:30709200:"Good, I've been waiting for you."
        # talk:30709201:"It's finally complete. The perfection of my draught, gleaming nectar-sweet."
        # talk:30709202:"Give it to Ranni and ensure she drinks it."
        assert t307006000_x71(text3=30709200, flag11=1034509316, mode5=1)
        """State 3"""
        # lot:101450:Amber Draught
        assert t307006000_x43(lot1=101450)
        """State 4"""
        # talk:30709210:"The dead-eyed doll lets down her guard in your presence, rather remarkably."
        # talk:30709211:"Though she might dip her hands in the dirt, and feign that icy persona…she's a frail, gentle girl at heart."
        def WhilePaused():
            RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
        assert t307006000_x72(text1=30709210, mode4=1)
    else:
        """State 5"""
        # talk:30709210:"The dead-eyed doll lets down her guard in your presence, rather remarkably."
        # talk:30709211:"Though she might dip her hands in the dirt, and feign that icy persona…she's a frail, gentle girl at heart."
        assert t307006000_x72(text1=30709210, mode4=1)
    """State 6"""
    assert t307006000_x15()
    """State 8"""
    return 0

def t307006000_x6():
    """State 0,1"""
    if GetEventFlag(1034509310):
        """State 2"""
        if GetEventFlag(1034509311):
            """State 5"""
            # talk:30701500:"I could have sworn I told you to trouble me no more..."
            # talk:30701501:"Are you here to tender your sincere apology, and undertake my task?"
            assert t307006000_x72(text1=30701500, mode4=1)
            """State 8"""
            call = t307006000_x7()
            if call.Get() == 0:
                """State 12"""
                assert t307006000_x11()
                Goto('L1')
            elif call.Get() == 1:
                pass
            elif call.Done():
                Goto('L1')
        else:
            """State 4"""
            # talk:30701300:"Have you fumbled out the correct answer now?"
            # talk:30701301:"Then you will undertake my task?"
            assert t307006000_x72(text1=30701300, mode4=1)
            """State 7"""
            call = t307006000_x7()
            if call.Get() == 0:
                """State 9"""
                Label('L0')
                assert t307006000_x8()
                Goto('L1')
            elif call.Get() == 1:
                pass
            elif call.Done():
                Goto('L1')
        """State 11"""
        assert t307006000_x10()
    else:
        """State 3"""
        # talk:30701000:"Well, well. You took me at my word."
        # talk:30701001:"Did you not realise I was merely being polite? You provincials never cease to amaze..."
        # talk:30701002:"Hmm, I suppose you're here now."
        # talk:30701003:"Perhaps I'll give you something to do."
        # talk:30701004:"I'd like you to find a woman called Nepheli, to administer a potion."
        # talk:30701005:"Even you can do that much, can't you?"
        assert t307006000_x72(text1=30701000, mode4=1)
        """State 6"""
        call = t307006000_x7()
        if call.Get() == 0:
            Goto('L0')
        elif call.Get() == 1:
            """State 10"""
            assert t307006000_x9()
        elif call.Done():
            pass
    """State 13"""
    Label('L1')
    return 0

def t307006000_x7():
    """State 0,1"""
    ClearPreviousMenuSelection()
    """State 2"""
    ClearTalkListData()
    """State 3"""
    # action:23071001:"Accept the task"
    AddTalkListData(1, 23071001, -1)
    # action:23071002:"Don't accept"
    AddTalkListData(2, 23071002, -1)
    """State 4"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 5"""
    if GetTalkListEntryResult() == 1:
        """State 6"""
        return 0
    elif GetTalkListEntryResult() == 2:
        """State 7"""
        return 1
    else:
        """State 8"""
        return 2

def t307006000_x8():
    """State 0,1"""
    # talk:30701100:"Good, good."
    # talk:30701101:"Now I shall hand over the potion in question."
    assert t307006000_x71(text3=30701100, flag11=1034509312, mode5=1)
    """State 2"""
    # lot:101400:Seluvis's Potion
    assert t307006000_x43(lot1=101400)
    """State 3"""
    # talk:30701110:"Find Nepheli, and ensure she drinks it."
    # talk:30701111:"I expect glad tidings. And soon."
    assert t307006000_x72(text1=30701110, mode4=1)
    """State 4"""
    return 0

def t307006000_x9():
    """State 0,1"""
    # talk:30701200:"I see..."
    # talk:30701201:"What a wretched bunch you Tarnished are."
    # talk:30701202:"Do you understand? I've given you a very fine chance."
    # talk:30701203:"If you complete this simple task, I will graciously permit you to learn from me."
    # talk:30701204:"Even you wish to serve our Lady well, do you not?"
    # talk:30701205:"Turn those little cogs upstairs, and return with the correct answer."
    assert t307006000_x71(text3=30701200, flag11=1034509310, mode5=1)
    """State 2"""
    return 0

def t307006000_x10():
    """State 0,1"""
    # talk:30701400:"..."
    # talk:30701401:"You are peerless in your dullardry."
    # talk:30701402:"Fine. I can feel my wits evaporating in your mere presence."
    # talk:30701403:"Don't bother wasting your breath on me again."
    assert t307006000_x71(text3=30701400, flag11=1034509311, mode5=1)
    """State 2"""
    return 0

def t307006000_x11():
    """State 0,1"""
    # talk:30701600:"Good, good."
    # talk:30701601:"As a man of abundant charity, I accept your apology."
    # talk:30701602:"Now I shall hand over the potion in question."
    assert t307006000_x71(text3=30701600, flag11=1034509312, mode5=1)
    """State 2"""
    # lot:101400:Seluvis's Potion
    assert t307006000_x43(lot1=101400)
    """State 3"""
    # talk:30701610:"Find Nepheli, and ensure she drinks it."
    # talk:30701611:"I expect glad tidings. And soon."
    assert t307006000_x72(text1=30701610, mode4=1)
    """State 4"""
    return 0

def t307006000_x12():
    """State 0,1"""
    if not GetEventFlag(1034509314):
        """State 4"""
        # talk:30703100:"You wish to begin right this moment?"
        # talk:30703101:"Well, your impatience, though boorish, is understandable. Let's have at it."
        assert t307006000_x71(text3=30703100, flag11=1034509314, mode5=1)
    else:
        """State 3"""
        if GetEventFlag(1034509328):
            """State 2"""
            SetRNGSeedIf(CompareRNGValue(CompareType.Equal, 0) != -1)
            ShuffleRNGSeedIf(not CompareRNGValue(CompareType.Equal, 0) != -1, 10)
            if CompareRNGValue(CompareType.GreaterOrEqual, 9) == True:
                """State 7"""
                # talk:30706000:"How's the puppet I gave you?"
                # talk:30706001:"A thing of exquisite craft, is it not?"
                assert t307006000_x72(text1=30706000, mode4=1)
                Goto('L0')
            else:
                pass
        else:
            pass
        """State 6"""
        # talk:30703200:"Begging for another lesson so soon?"
        # talk:30703201:"There remains much to be done. Make it quick."
        assert t307006000_x72(text1=30703200, mode4=1)
    """State 5"""
    Label('L0')
    assert t307006000_x15()
    """State 8"""
    return 0

def t307006000_x13():
    """State 0,1"""
    if not GetEventFlag(1034509315):
        """State 7"""
        assert t307006000_x39()
        """State 2"""
        # talk:30709100:"Ah, are you still here?"
        # talk:30709101:"Oh yes, I should give you your reward."
        # talk:30709102:"Please, it's all yours. Splendid work. Just marvellous."
        assert t307006000_x71(text3=30709100, flag11=1034509315, mode5=1)
        """State 4"""
        # lot:101410:Magic Scorpion Charm
        assert t307006000_x43(lot1=101410)
        """State 5"""
        # talk:30709110:"Now, just you wait. The merriment is soon to begin."
        # talk:30709111:"The scheme I promised is to be revealed very shortly..."
        def WhilePaused():
            RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
        assert t307006000_x72(text1=30709110, mode4=1)
    else:
        """State 3"""
        # talk:30709500:"You'll be flabbergasted, I can assure you."
        # talk:30709501:"The scheme I promised is to be revealed very shortly..."
        assert t307006000_x72(text1=30709500, mode4=1)
    """State 6"""
    assert t307006000_x15()
    """State 8"""
    return 0

def t307006000_x14():
    """State 0,2"""
    if GetEventFlagValue(1034509345, 3) > 3:
        """State 3"""
        if not GetEventFlag(1034509338):
            """State 4"""
            # talk:30708000:"You're proving to be quite the puppeteer."
            # talk:30708001:"I've not had an apprentice for…a very long time indeed."
            assert t307006000_x71(text3=30708000, flag11=1034509338, mode5=1)
        else:
            pass
    else:
        """State 1"""
        if GetEventFlag(1034502726):
            """State 5"""
            # talk:30703300:"Come now, the pretence of comprehension becomes you not."
            # talk:30703301:"Bend over backwards any further and you're apt to break."
            assert t307006000_x72(text1=30703300, mode4=1)
        else:
            pass
    """State 6"""
    return 0

def t307006000_x15():
    """State 0,6"""
    SetEventFlag(1034509346, FlagState.On)
    while Loop('mainloop'):
        """State 1"""
        Label('L0')
        ClearPreviousMenuSelection()
        while True:
            """State 2"""
            ClearTalkListData()
            """State 8"""
            assert t307006000_x16(val12=8850, val13=8854, val14=1034509450, z7=0)
            """State 3"""
            ShowShopMessage(TalkOptionsType.Regular)
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 4"""
            if GetTalkListEntryResult() == 1:
                """State 5"""
                OpenRegularShop(100275, 100299)
                assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
                continue
            elif GetTalkListEntryResult() == 2:
                """State 7"""
                OpenPuppetShop(100300, 100324)
                assert not (CheckSpecificPersonMenuIsOpen(28, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
                continue
            elif GetTalkListEntryResult() == 3:
                """State 11"""
                assert t307006000_x18()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 4:
                """State 12"""
                assert t307006000_x19()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 5:
                Break('mainloop')
            elif GetTalkListEntryResult() == 6:
                """State 10"""
                assert t307006000_x17()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 7:
                """State 14"""
                assert t307006000_x27()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 8:
                """State 15"""
                assert t307006000_x28()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 9:
                """State 16"""
                assert t307006000_x29()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 10:
                """State 17"""
                assert t307006000_x30()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 11:
                """State 18"""
                assert t307006000_x31()
            elif GetTalkListEntryResult() == 12:
                """State 19"""
                assert t307006000_x32()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 13:
                """State 20"""
                assert t307006000_x33()
                Continue('mainloop')
            elif GetTalkListEntryResult() == 50:
                """State 21"""
                # action:23160026:"Don't give a scroll"
                assert t307006000_x38(z5=0, val6=8850, val7=8854, val8=1034509450, val9=23160021, action1=23160026)
                continue
            else:
                """State 9"""
                assert t307006000_x14()
            """State 22"""
            return 0
    """State 13"""
    assert t307006000_x20()
    Goto('L0')

def t307006000_x16(val12=8850, val13=8854, val14=1034509450, z7=0):
    """State 0,1"""
    # action:23070006:"Study sorcery"
    AddTalkListData(1, 23070006, -1)
    # action:23070007:"Obtain a puppet"
    AddTalkListDataIf(GetEventFlag(1034509329), 2, 23070007, -1)
    """State 4"""
    assert t307006000_x37(val12=val12, val13=val13, val14=val14, z7=z7)
    """State 3"""
    assert t307006000_x21()
    """State 2"""
    # action:20000009:"Leave"
    AddTalkListData(99, 20000009, -1)
    """State 5"""
    return 0

def t307006000_x17():
    """State 0,5"""
    # talk:30705000:"You break into a man's private chambers, rooting about as you please?"
    # talk:30705001:"Your oafishness knows no bounds."
    # talk:30705002:"Fine and well."
    # talk:30705003:"You tricked Nepheli, and had her drink the potion."
    # talk:30705004:"I believe that makes you my accomplice."
    # talk:30705005:"You yearn for a puppet of your own, hmm?"
    # talk:30705006:"Well, normally one of your stature would never be allowed."
    # talk:30705007:"But perhaps I can make a very special exception."
    # talk:30705008:"Now, choose."
    assert t307006000_x72(text1=30705000, mode4=1)
    """State 3"""
    ClearTalkActionState()
    """State 1"""
    OpenDupeShop(False, 100300, 100309)
    assert not (CheckSpecificPersonMenuIsOpen(31, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 2"""
    if DidYouDoSomethingInTheMenu(3):
        """State 4"""
        SetEventFlag(1034509328, FlagState.On)
        SetEventFlag(1034509347, FlagState.On)
    else:
        pass
    """State 6"""
    return 0

def t307006000_x18():
    """State 0,1"""
    # talk:30704100:"So, you had Nepheli drink the potion? Truly?"
    # talk:30704101:"Hmm. Then perhaps something was amiss with it."
    # talk:30704102:"It's concocted from the finest ingredients. But perhaps I should review the recipe."
    # talk:30704103:"I may have expected too much of her, to begin with."
    assert t307006000_x71(text3=30704100, flag11=1034509332, mode5=1)
    """State 2"""
    return 0

def t307006000_x19():
    """State 0,1"""
    # talk:30704000:"Well, well. You're asking me about that, are you?"
    # talk:30704001:"The task was left to you and the mongrel, was it not?"
    # talk:30704002:"Not only are you incompetent, but shameless to boot."
    # talk:30704003:"Well...there's no helping it."
    # talk:30704004:"Now's as good a time as any. I'll let you in on it."
    # talk:30704005:"There's a glintstone sorcerer by the name of Sellen in Limgrave."
    # talk:30704006:"She owes me for the help I gave her when she was expelled from the academy."
    # talk:30704007:"I asked her to look into the matter some time ago."
    # talk:30704008:"I'll write you a letter of introduction. Go ask her."
    assert t307006000_x71(text3=30704000, flag11=1034509330, mode5=1)
    """State 2"""
    # lot:101430:Seluvis's Introduction
    assert t307006000_x43(lot1=101430)
    """State 3"""
    return 0

def t307006000_x20():
    """State 0,1"""
    # talk:30711000:"Oh, perhaps you've already noticed."
    # talk:30711001:"The nightly wolf howling that's been disturbing the peace here."
    # talk:30711002:"If that bothersome mutt, Blaidd, is back in town,"
    # talk:30711003:"then tell him to pack up and ship out."
    # talk:30711004:"I never liked the din of a dog's howl."
    # talk:30711005:"From a mongrel like him, it's simply agony."
    assert t307006000_x71(text3=30711000, flag11=1034509331, mode5=1)
    """State 2"""
    return 0

def t307006000_x21():
    """State 0,1"""
    assert t307006000_x22()
    """State 2"""
    assert t307006000_x23()
    """State 3"""
    assert t307006000_x24()
    """State 4"""
    return 0

def t307006000_x22():
    """State 0,1"""
    SetEventFlag(1034509317, FlagState.Off)
    SetEventFlag(1034509318, FlagState.Off)
    SetEventFlag(1034509319, FlagState.Off)
    SetEventFlag(1034509320, FlagState.Off)
    SetEventFlag(1034509321, FlagState.Off)
    SetEventFlag(1034509322, FlagState.Off)
    SetEventFlag(1034509323, FlagState.Off)
    SetEventFlag(1034509324, FlagState.Off)
    SetEventFlag(1034509325, FlagState.Off)
    SetEventFlag(1034509326, FlagState.Off)
    SetEventFlag(1034509327, FlagState.Off)
    """State 3"""
    assert t307006000_x25()
    """State 4"""
    assert t307006000_x26()
    """State 2"""
    SetEventFlagIf(not GetEventFlag(1034509332) and not GetEventFlag(11109919), 1034509321, FlagState.On)
    """State 5"""
    return 0

def t307006000_x23():
    """State 0,1"""
    return 0

def t307006000_x24():
    """State 0,1"""
    # action:23070016:"About Nepheli"
    AddTalkListDataIf(GetEventFlag(1034509321), 3, 23070016, -1)
    # action:23070009:"About Nokron"
    AddTalkListDataIf(GetEventFlag(1034509319), 4, 23070009, -1)
    # action:23070017:"Talk"
    AddTalkListDataIf(GetEventFlag(1034509320), 5, 23070017, -1)
    # action:23070008:"About your chambers"
    AddTalkListDataIf(GetEventFlag(1034509317), 6, 23070008, -1)
    # action:23070010:"I want a new puppet"
    AddTalkListDataIf(GetEventFlag(1034509318), 7, 23070010, -1)
    # action:23070011:"About the scheme"
    AddTalkListDataIf(GetEventFlag(1034509322), 8, 23070011, -1)
    # action:23070015:"About your scheme"
    AddTalkListDataIf(GetEventFlag(1034509323), 9, 23070015, -1)
    # action:23070018:"About Amber Starlight"
    AddTalkListDataIf(GetEventFlag(1034509324), 10, 23070018, -1)
    # action:23070012:"Give Amber Starlight"
    AddTalkListDataIf(GetEventFlag(1034509325), 11, 23070012, -1)
    # action:23070013:"About the draught"
    AddTalkListDataIf(GetEventFlag(1034509326), 12, 23070013, -1)
    # action:23070014:"About the draught"
    AddTalkListDataIf(GetEventFlag(1034509327), 13, 23070014, -1)
    """State 2"""
    return 0

def t307006000_x25():
    """State 0,2,1"""
    if GetEventFlag(12029155):
        """State 5"""
        if GetEventFlag(1034509330):
            pass
        else:
            """State 6"""
            SetEventFlag(1034509319, FlagState.On)
    else:
        pass
    """State 7"""
    Label('L0')
    return 0
    """Unused"""
    """State 3"""
    if GetEventFlag(1034509331):
        Goto('L0')
    else:
        pass
    """State 4"""
    SetEventFlag(1034509320, FlagState.On)
    Goto('L0')

def t307006000_x26():
    """State 0,1"""
    if GetEventFlag(400146):
        """State 2"""
        if GetEventFlag(1034509328):
            """State 4"""
            if GetEventFlagValue(1034509339, 3) > 2:
                """State 5"""
                if GetEventFlag(1034509329):
                    """State 7"""
                    if GetEventFlag(1034509338):
                        """State 8"""
                        if GetEventFlag(1034509333):
                            """State 9"""
                            # goods:8142:Amber Starlight
                            if (ComparePlayerInventoryNumber(ItemType.Goods, 8142, CompareType.GreaterOrEqual,
                                1, False) or GetEventFlag(1034509335)):
                                """State 10"""
                                if GetEventFlag(1034509335):
                                    """State 11"""
                                    if GetEventFlag(1034509316):
                                        """State 12"""
                                        if GetEventFlag(1034509336):
                                            """State 13"""
                                            if GetEventFlagValue(1034509342, 3) > 3:
                                                """State 14"""
                                                if GetEventFlag(1034509337):
                                                    pass
                                                else:
                                                    """State 21"""
                                                    SetEventFlag(1034509327, FlagState.On)
                                            else:
                                                pass
                                        else:
                                            """State 20"""
                                            SetEventFlag(1034509326, FlagState.On)
                                    else:
                                        pass
                                else:
                                    """State 19"""
                                    SetEventFlag(1034509325, FlagState.On)
                            else:
                                """State 18"""
                                SetEventFlag(1034509324, FlagState.On)
                        else:
                            """State 16"""
                            if GetEventFlag(1034509334):
                                """State 15"""
                                SetEventFlag(1034509323, FlagState.On)
                            else:
                                """State 17"""
                                SetEventFlag(1034509322, FlagState.On)
                    else:
                        pass
                else:
                    """State 6"""
                    SetEventFlag(1034509318, FlagState.On)
            else:
                pass
        else:
            """State 3"""
            SetEventFlag(1034509317, FlagState.On)
    else:
        pass
    """State 22"""
    return 0

def t307006000_x27():
    """State 0,1"""
    # talk:30707000:"What's that? You want another puppet?"
    # talk:30707001:"Quite the keen paramour, aren't we."
    # talk:30707002:"But, I'm afraid each and every one is like a child to me."
    # talk:30707003:"I can hardly just give them away."
    # talk:30707004:"Oh dear, what's to be done?"
    # talk:30707005:"Why don't you...fetch me some starlight shards?"
    # talk:30707006:"If you can manage it, I'll gladly prepare a new puppet for you."
    # talk:30707007:"The soul of every puppet has its own ambience. You'll soon come to know, once you possess a few."
    # talk:30707008:"And once each's predilections are known to you, the better you'll be able to love them."
    # talk:30707009:"Oh yes, you have much to look forward to, further down this road."
    assert t307006000_x71(text3=30707000, flag11=1034509329, mode5=1)
    """State 2"""
    return 0

def t307006000_x28():
    """State 0,5"""
    assert t307006000_x39()
    """State 1"""
    # talk:30708100:"Perhaps, you'd be interested in a little scheme of mine?"
    # talk:30708101:"It will produce the finest of puppets."
    # talk:30708102:"Which I aspire to cherish with these very hands."
    # talk:30708103:"A ploy to fool even Lady Ranni... How does that sound?"
    def WhilePaused():
        RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
    assert t307006000_x72(text1=30708100, mode4=1)
    """State 2"""
    call = t307006000_x34()
    def WhilePaused():
        RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
    if call.Get() == 0:
        """State 3"""
        # talk:30708200:"Ahh, I knew I had you pegged."
        # talk:30708201:"You're just like me."
        # talk:30708202:"Then I'd like you to procure something."
        # talk:30708203:"A rather unique starlight shard that glistens with amber."
        # talk:30708204:"With that, my special draught will gleam with nectar-sweetness."
        # talk:30708205:"And even a demigod would be slave to its charms..."
        def WhilePaused():
            RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
        assert t307006000_x71(text3=30708200, flag11=1034509333, mode5=1)
    elif call.Get() == 1:
        """State 4"""
        # talk:30708300:"Very good."
        # talk:30708301:"A wise choice, indeed."
        # talk:30708302:"You passed my little test with flying colours."
        # talk:30708303:"I was merely gauging your loyalty to Lady Ranni."
        # talk:30708304:"Well done, I'm very proud of you."
        # talk:30708305:"Let's both do our utmost in service of our Lady."
        assert t307006000_x71(text3=30708300, flag11=1034509334, mode5=1)
    elif call.Done():
        pass
    """State 6"""
    return 0

def t307006000_x29():
    """State 0,5"""
    assert t307006000_x39()
    """State 1"""
    # talk:30708400:"Ah ha. Might you be interested after all?"
    # talk:30708401:"In a fine scheme to sport with Lady Ranni?"
    def WhilePaused():
        RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
    assert t307006000_x72(text1=30708400, mode4=1)
    """State 2"""
    call = t307006000_x34()
    def WhilePaused():
        RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
    if call.Get() == 0:
        """State 3"""
        # talk:30708200:"Ahh, I knew I had you pegged."
        # talk:30708201:"You're just like me."
        # talk:30708202:"Then I'd like you to procure something."
        # talk:30708203:"A rather unique starlight shard that glistens with amber."
        # talk:30708204:"With that, my special draught will gleam with nectar-sweetness."
        # talk:30708205:"And even a demigod would be slave to its charms..."
        def WhilePaused():
            RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
        assert t307006000_x71(text3=30708200, flag11=1034509333, mode5=1)
    elif call.Get() == 1:
        """State 4"""
        # talk:30708500:"Alright, enough of these games."
        # talk:30708501:"Your test is well and truly over."
        # talk:30708502:"Wag your tail for master all you like, but your loyalty is merely blind."
        # talk:30708503:"I fear your wretched provinciality is apt to burst. You're oozing at the seams."
        assert t307006000_x72(text1=30708500, mode4=1)
    elif call.Done():
        pass
    """State 6"""
    return 0

def t307006000_x30():
    """State 0,2"""
    assert t307006000_x39()
    """State 1"""
    # talk:30708250:"Procure it for me."
    # talk:30708251:"The rather unique starlight shard that glistens with amber."
    # talk:30708252:"With that, my special draught will gleam with nectar-sweetness."
    # talk:30708253:"And even a demigod would be slave to its charms..."
    def WhilePaused():
        RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
    assert t307006000_x72(text1=30708250, mode4=1)
    """State 3"""
    return 0

def t307006000_x31():
    """State 0,1"""
    # goods:8142:Amber Starlight
    PlayerEquipmentQuantityChange(ItemType.Goods, 8142, -1)
    """State 2"""
    # talk:30709000:"Well, well, you managed to lay your hands on it!"
    # talk:30709001:"The blessed day is finally upon us..."
    # talk:30709002:"Goodness gracious, the way it glistens...utterly enchanting."
    # talk:30709003:"To think, this was once a demigod's very fate..."
    # talk:30709004:"My oh my oh my..."
    assert t307006000_x70(text4=30709000, flag12=1034509335, mode6=1)
    """State 3"""
    return 0

def t307006000_x32():
    """State 0,2"""
    assert t307006000_x39()
    """State 1"""
    # talk:30709300:"You...understand, don't you?"
    # talk:30709301:"That once you have Ranni drink my draught, my scheme will come to fruition."
    # talk:30709302:"And we, well, we'll be in a position to claim the very finest puppet ever crafted."
    # talk:30709303:"Just imagine...the pure elation..."
    def WhilePaused():
        RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
    assert t307006000_x71(text3=30709300, flag11=1034509336, mode5=1)
    """State 3"""
    return 0

def t307006000_x33():
    """State 0,2"""
    assert t307006000_x39()
    """State 1"""
    # talk:30709400:"Come now, don't make me wait."
    # talk:30709401:"I can barely contain myself as it is..."
    def WhilePaused():
        RequestAnimationIf(GetWorkValue(1) == 1, 90305, -1)
    assert t307006000_x71(text3=30709400, flag11=1034509337, mode5=1)
    """State 3"""
    return 0

def t307006000_x34():
    """State 0,1"""
    ClearPreviousMenuSelection()
    """State 2"""
    ClearTalkListData()
    """State 3"""
    # action:23071009:"I'm interested"
    AddTalkListData(1, 23071009, -1)
    # action:23071010:"I'm not interested"
    AddTalkListData(2, 23071010, -1)
    """State 4"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 5"""
    if GetTalkListEntryResult() == 1:
        """State 6"""
        return 0
    elif GetTalkListEntryResult() == 2:
        """State 7"""
        return 1
    else:
        """State 8"""
        return 2

def t307006000_x35(flag9=1034502720, flag10=1034502721):
    """State 0,1"""
    if not GetEventFlag(flag9):
        """State 3"""
        # talk:30780000:"Agh!"
        assert t307006000_x73(text2=30780000, flag9=flag9, mode3=1)
    elif not GetEventFlag(flag10):
        """State 4"""
        # talk:30780100:"Enough of that, now."
        # talk:30780101:"Have you forgotten that we both serve the same Lady?"
        assert t307006000_x73(text2=30780100, flag9=flag10, mode3=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t307006000_x36():
    """State 0,7"""
    # talk:30701700:"I've no time for idle chit chat."
    # talk:30701701:"The only thing I will hear from you is a report of your task's completion."
    # talk:30701702:"Are we understood? Then off you trot."
    # talk:30701703:"I have enough on my plate."
    assert t307006000_x72(text1=30701700, mode4=1)
    """State 8"""
    assert t307006000_x22()
    """State 1"""
    if not GetEventFlag(1034509319):
        pass
    else:
        """State 2"""
        ClearPreviousMenuSelection()
        """State 3"""
        ClearTalkListData()
        """State 4"""
        # action:23071014:"Ask about Nokron"
        AddTalkListData(1, 23071014, -1)
        # action:23071015:"Leave"
        AddTalkListData(2, 23071015, -1)
        """State 5"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 6"""
        if GetTalkListEntryResult() == 1:
            """State 9"""
            assert t307006000_x19()
        else:
            pass
    """State 10"""
    return 0

def t307006000_x37(val12=8850, val13=8854, val14=1034509450, z7=0):
    """State 0,2"""
    call = t307006000_x76(val6=val12, val7=val13, val8=val14, z5=z7)
    if call.Get() == 1:
        """State 1"""
        Label('L0')
        # action:23070019:"Hand over the scroll"
        AddTalkListData(50, 23070019, -1)
    elif call.Done():
        """State 3"""
        call = t307006000_x76(val6=8866, val7=8866, val8=1034509455, z5=z7)
        if call.Get() == 1:
            Goto('L0')
        elif call.Done():
            pass
    """State 4"""
    return 0

def t307006000_x38(z5=0, val6=8850, val7=8854, val8=1034509450, val9=23160021, action1=23160026):
    """State 0"""
    while True:
        """State 1"""
        ClearTalkListData()
        """State 5"""
        assert t307006000_x77(val11=1, val9=val9, val6=val6, val7=val7, val8=val8, z6=0)
        """State 8"""
        assert t307006000_x77(val11=50, val9=23160028, val6=8866, val7=8866, val8=1034509455, z6=0)
        """State 4"""
        # action:23160026:"Don't give a scroll"
        AddTalkListData(99, action1, -1)
        """State 2"""
        ShowShopMessage(TalkOptionsType.Old)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 3"""
        if GetTalkListEntryResult() == 0 or GetTalkListEntryResult() == 99:
            break
        elif GetTalkListEntryResult() == 50:
            """State 9"""
            # talk:30710000:"Hmm. Is that a scroll?"
            # talk:30710001:"I won't bother to ask where you pilfered it, but..."
            # talk:30710002:"You're correct to assume I'm one of the few who can decipher it."
            # talk:30710003:"So, I'm perfectly happy to take it off your hands."
            # talk:30710004:"That said, don't you dare get your hopes up."
            # talk:30710005:"More often than not, new knowledge is merely an opportunity to reflect…"
            # talk:30710006:"…upon the mediocrity of one's intellect."
            assert t307006000_x78(val10=50, val6=8866, val8=1034509455, text1=30710000)
            """State 7"""
            Label('L0')
            call = t307006000_x76(val6=val6, val7=val7, val8=val8, z5=z5)
            if call.Get() == 1:
                pass
            elif call.Done():
                """State 10"""
                call = t307006000_x76(val6=8866, val7=8866, val8=1034509455, z5=z5)
                if call.Get() == 1:
                    pass
                elif call.Done():
                    break
        else:
            """State 6"""
            # talk:30710000:"Hmm. Is that a scroll?"
            # talk:30710001:"I won't bother to ask where you pilfered it, but..."
            # talk:30710002:"You're correct to assume I'm one of the few who can decipher it."
            # talk:30710003:"So, I'm perfectly happy to take it off your hands."
            # talk:30710004:"That said, don't you dare get your hopes up."
            # talk:30710005:"More often than not, new knowledge is merely an opportunity to reflect…"
            # talk:30710006:"…upon the mediocrity of one's intellect."
            assert t307006000_x78(val10=1, val6=val6, val8=val8, text1=30710000)
            Goto('L0')
    """State 11"""
    return 0

def t307006000_x39():
    """State 0,1"""
    if ((RelativeAngleBetweenTwoPlayersWithAxis(15) < 15 and GetDistanceToPlayer() > 1) or RelativeAngleBetweenTwoPlayersWithAxis(-15)
        < 15):
        """State 2"""
        SetWorkValue(1, 1)
    else:
        """State 3"""
        SetWorkValue(1, 0)
    """State 4"""
    return 0

def t307006000_x40(actionbutton1=6000, flag5=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag5) or GetEventFlag(flag13) or GetEventFlag(flag14) or GetEventFlag(flag15) or
                GetEventFlag(flag16))
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag13) and not GetEventFlag(flag14)
            and not GetEventFlag(flag15) and not GetEventFlag(flag16))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t307006000_x41():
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

def t307006000_x42():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t307006000_x43(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t307006000_x44(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t307006000_x60()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t307006000_x41()
    else:
        """State 4,7"""
        call = t307006000_x75()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t307006000_x41()
    """State 9"""
    return 0

def t307006000_x45():
    """State 0,1"""
    assert t307006000_x41()
    """State 2"""
    return 0

def t307006000_x46(flag1=3563, flag2=3561, flag3=3562, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t307006000_x63(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t307006000_x62()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t307006000_x47(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t307006000_x50(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t307006000_x54(val1=val1, z1=z1)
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
            call = t307006000_x56(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t307006000_x67() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t307006000_x52(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t307006000_x48(val2=10, val3=12):
    """State 0,1"""
    call = t307006000_x58(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t307006000_x44(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t307006000_x49(flag1=3563, val2=10, val3=12):
    """State 0,8"""
    assert t307006000_x80()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t307006000_x61()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t307006000_x41()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t307006000_x50(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t307006000_x51(machine1=2000, val15=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t307006000_x40(actionbutton1=actionbutton1, flag5=flag5, flag13=6000, flag14=6000, flag15=6000,
                flag16=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t307006000_x51(machine1=_, val15=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val15
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t307006000_x52(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t307006000_x41()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t307006000_x53()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t307006000_x68()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t307006000_x53():
    """State 0,1"""
    assert t307006000_x51(machine1=1101, val15=1101)
    """State 2"""
    return 0

def t307006000_x54(val1=5, z1=1):
    """State 0,2"""
    assert t307006000_x64()
    """State 1"""
    call = t307006000_x55()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t307006000_x66()
    """State 4"""
    return 0

def t307006000_x55():
    """State 0,1"""
    assert t307006000_x51(machine1=1000, val15=1000)
    """State 2"""
    return 0

def t307006000_x56(val5=12):
    """State 0,1"""
    call = t307006000_x57()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t307006000_x67()
    """State 3"""
    return 0

def t307006000_x57():
    """State 0,1"""
    assert t307006000_x51(machine1=1100, val15=1100)
    """State 2"""
    return 0

def t307006000_x58(val2=10, val3=12):
    """State 0,5"""
    assert t307006000_x80()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t307006000_x59()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t307006000_x69()
    """Unused"""
    """State 6"""
    return 0

def t307006000_x59():
    """State 0,2"""
    call = t307006000_x51(machine1=1102, val15=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t307006000_x60():
    """State 0,1"""
    assert t307006000_x51(machine1=1001, val15=1001)
    """State 2"""
    return 0

def t307006000_x61():
    """State 0,1"""
    assert t307006000_x51(machine1=1103, val15=1103)
    """State 2"""
    return 0

def t307006000_x62():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t307006000_x63(flag1=3563, flag2=3561, flag3=3562, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t307006000_x47(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t307006000_x49(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t307006000_x48(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t307006000_x79() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t307006000_x64():
    """State 0,1"""
    assert t307006000_x65()
    """State 2"""
    return 0

def t307006000_x65():
    """State 0,1"""
    assert t307006000_x51(machine1=1104, val15=1104)
    """State 2"""
    return 0

def t307006000_x66():
    """State 0,1"""
    call = t307006000_x51(machine1=1201, val15=1201)
    if call.Get() == 1:
        """State 2"""
        assert t307006000_x45()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t307006000_x67():
    """State 0,1"""
    call = t307006000_x51(machine1=1300, val15=1300)
    if call.Get() == 1:
        """State 2"""
        assert t307006000_x45()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t307006000_x68():
    """State 0,1"""
    call = t307006000_x51(machine1=1301, val15=1301)
    if call.Get() == 1:
        """State 2"""
        assert t307006000_x45()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t307006000_x69():
    """State 0,1"""
    call = t307006000_x51(machine1=1302, val15=1302)
    if call.Get() == 1:
        """State 2"""
        assert t307006000_x45()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t307006000_x70(text4=30709000, flag12=1034509335, mode6=1):
    """State 0,5"""
    assert t307006000_x42() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag12, FlagState.On)
    """State 1"""
    # talk:30709000:"Well, well, you managed to lay your hands on it!"
    # talk:30709001:"The blessed day is finally upon us..."
    # talk:30709002:"Goodness gracious, the way it glistens...utterly enchanting."
    # talk:30709003:"To think, this was once a demigod's very fate..."
    # talk:30709004:"My oh my oh my..."
    TalkToPlayer(text4, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t307006000_x71(text3=_, flag11=_, mode5=1):
    """State 0,5"""
    assert t307006000_x42() and CheckSpecificPersonTalkHasEnded(0)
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
    SetEventFlag(flag11, FlagState.On)
    """State 6"""
    return 0

def t307006000_x72(text1=_, mode4=1):
    """State 0,4"""
    assert t307006000_x42() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode4 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t307006000_x73(text2=_, flag9=_, mode3=1):
    """State 0,5"""
    assert t307006000_x74() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 1"""
    TalkToPlayer(text2, -1, -1, 1)
    """State 4"""
    if mode3 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t307006000_x74():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t307006000_x75():
    """State 0,1"""
    assert t307006000_x51(machine1=1002, val15=1002)
    """State 2"""
    return 0

def t307006000_x76(val6=_, val7=_, val8=_, z5=0):
    """State 0,1"""
    SetWorkValue(z5, 0)
    while True:
        """State 2"""
        if (ComparePlayerInventoryNumber(ItemType.Goods, val6 + GetWorkValue(z5), CompareType.GreaterOrEqual, 1,
            False) and not GetEventFlag(val8 + GetWorkValue(z5))):
            """State 4"""
            return 1
        elif GetWorkValue(z5) > val7 - val6:
            break
        else:
            """Pass"""
            SetWorkValue(z5, GetWorkValue(z5) + 1)
    """State 3"""
    return 0

def t307006000_x77(val11=_, val9=_, val6=_, val7=_, val8=_, z6=0):
    """State 0,1"""
    SetWorkValue(z6, 0)
    while True:
        """State 2"""
        AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, val6 + GetWorkValue(z6), CompareType.GreaterOrEqual, 1, False) and not GetEventFlag(val8 + GetWorkValue(z6)),
                          val11 + GetWorkValue(z6), val9 + GetWorkValue(z6), -1)
        if GetWorkValue(z6) > val7 - val6:
            break
        else:
            """Pass"""
            SetWorkValue(z6, GetWorkValue(z6) + 1)
    """State 3,4"""
    return 0

def t307006000_x78(val10=_, val6=_, val8=_, text1=30710000):
    """State 0,1"""
    PlayerEquipmentQuantityChange(ItemType.Goods, val6 + GetTalkListEntryResult() - val10, -1)
    """State 2"""
    SetEventFlag(val8 + GetTalkListEntryResult() - val10, FlagState.On)
    """State 3"""
    assert t307006000_x72(text1=text1, mode4=1)
    """State 4"""
    return 0

def t307006000_x79():
    """State 0,1"""
    assert t307006000_x41()
    """State 2"""
    return 0

def t307006000_x80():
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

