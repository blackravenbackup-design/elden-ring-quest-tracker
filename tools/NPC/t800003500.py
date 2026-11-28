# -*- coding: utf-8 -*-
def t800003500_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t800003500_x52(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    Quit()

def t800003500_1000():
    """State 0,2,3"""
    assert t800003500_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t800003500_1001():
    """State 0,2,3"""
    assert t800003500_x1()
    """State 1"""
    EndMachine(1001)
    Quit()

def t800003500_1101():
    """State 0,2,3"""
    assert t800003500_x2()
    """State 1"""
    EndMachine(1101)
    Quit()

def t800003500_1102():
    """State 0,2,3"""
    t800003500_x3()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t800003500_1103():
    """State 0,2,3"""
    assert t800003500_x4()
    """State 1"""
    EndMachine(1103)
    Quit()

def t800003500_2000():
    """State 0,2,3"""
    assert t800003500_x5(val6=10, z5=12)
    """State 1"""
    EndMachine(2000)
    Quit()

def t800003500_x0():
    """State 0,1"""
    if GetEventFlag(4705):
        """State 3"""
        assert t800003500_x6()
    else:
        """State 2"""
        pass
    """State 8"""
    Label('L0')
    return 0
    """Unused"""
    """State 4"""
    assert t800003500_x7()
    Goto('L0')
    """State 5"""
    assert t800003500_x8()
    Goto('L0')
    """State 6"""
    assert t800003500_x9()
    Goto('L0')
    """State 7"""
    assert t800003500_x10()
    Goto('L0')

def t800003500_x1():
    """State 0,2,6"""
    # talk:80080300:"Is that all you were, mate?"
    assert t800003500_x77(text1=80080300, mode3=1)
    """State 7"""
    Label('L0')
    return 0
    """Unused"""
    """State 1"""
    Goto('L1')
    """State 3,4"""
    Goto('L0')
    """State 5"""
    Label('L1')
    # talk:80081300:"I'll never forgive your kind..."
    assert t800003500_x77(text1=80081300, mode3=1)
    Goto('L0')

def t800003500_x2():
    """State 0,1,3,7"""
    assert t800003500_x41()
    """State 8"""
    Label('L0')
    return 0
    """Unused"""
    """State 2"""
    Goto('L1')
    """State 4,5"""
    Goto('L0')
    """State 6"""
    Label('L1')
    assert t800003500_x42()
    Goto('L0')

def t800003500_x3():
    """State 0,2"""
    if not GetEventFlag(1042369303):
        """State 3,7"""
        SetEventFlag(1042369303, FlagState.On)
        """State 6"""
        SetEventFlag(1042362710, FlagState.On)
        """State 9,11,15"""
        # talk:80080200:"I knew you for a highwayman all along."
        # talk:80080201:"Then it's time you learnt a lesson."
        # talk:80080202:"Our people will not stand for your barbarism!"
        assert t800003500_x77(text1=80080200, mode3=1)
    elif not GetEventFlag(1042362710):
        """State 4,8"""
        SetEventFlag(1042362710, FlagState.On)
    else:
        """State 5"""
        pass
    """State 1"""
    Label('L0')
    Quit()
    """Unused"""
    """State 10"""
    Goto('L1')
    """State 12,13"""
    Goto('L0')
    """State 14"""
    Label('L1')
    # talk:80081200:"I see. I see how it is! You were one of them all along!"
    # talk:80081201:"Trying to trample us underfoot, you grace-given bastard?"
    assert t800003500_x77(text1=80081200, mode3=1)
    Goto('L0')
    """State 16"""
    return 0

def t800003500_x4():
    """State 0,2,6"""
    # talk:80080400:"Is this...how it ends?"
    # talk:80080401:"I'll never find..."
    assert t800003500_x77(text1=80080400, mode3=1)
    """State 7"""
    Label('L0')
    return 0
    """Unused"""
    """State 1"""
    Goto('L1')
    """State 3,4"""
    Goto('L0')
    """State 5"""
    Label('L1')
    # talk:80081400:"Your kind...will all be razed clean."
    # talk:80081401:"By the frenzied flame...of chaos..."
    assert t800003500_x77(text1=80081400, mode3=1)
    Goto('L0')

def t800003500_x5(val6=10, z5=12):
    """State 0"""
    while True:
        """State 4"""
        Label('L0')
        if GetEventFlag(4705):
            """State 2,9"""
            call = t800003500_x40()
            if call.Done():
                break
            elif not GetEventFlag(4705):
                pass
        elif GetEventFlag(4717):
            """State 5,6"""
            assert not GetEventFlag(4717)
        else:
            """State 3,7"""
            # actionbutton:6000:"Talk"
            call = t800003500_x46(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                                  flag4=6000)
            if call.Done():
                break
            elif GetEventFlag(4705) or GetEventFlag(4709):
                pass
    """State 10"""
    Label('L1')
    return 0
    """Unused"""
    """State 1,8"""
    call = t800003500_x39(val6=val6, z5=z5)
    if call.Done():
        Goto('L1')
    elif not GetEventFlag(4709):
        Goto('L0')

def t800003500_x6():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(20008, -1)
    assert t800003500_x13()
    """State 2"""
    return 0

def t800003500_x7():
    """State 0,1"""
    assert t800003500_x21()
    """State 2"""
    return 0

def t800003500_x8():
    """State 0,1"""
    assert t800003500_x28()
    """State 2"""
    return 0

def t800003500_x9():
    """State 0,1"""
    if not GetEventFlag(35000500):
        """State 2"""
        assert t800003500_x37()
    else:
        """State 3"""
        assert t800003500_x38()
    """State 4"""
    return 0

def t800003500_x10():
    """State 0,3"""
    if not GetEventFlag(35000500):
        """State 4,6"""
        # talk:80007100:"The frenzied flame...burned me..."
        # talk:80007101:"I was not... a suitable home."
        # talk:80007102:"Unknown warrior..."
        # talk:80007103:"You, who reached the Three Fingers' abyss..."
        # talk:80007104:"Tell the one... Who will become Lord..."
        # talk:80007105:"Divest yourself of everything, and head to the door."
        # talk:80007106:"Divest yourself of everything..."
        # talk:80007107:"And pray to the Lord..."
        # talk:80007108:"To melt away the curses, suffering, and despair. And the Order, entire."
        # talk:80007109:"May chaos...take the world."
        # talk:80007110:"..."
        def WhilePaused():
            RequestAnimation(20041, -1)
        assert t800003500_x76(text2=80007100, mode4=1)
    else:
        """State 5,7"""
        # talk:80001500:"The howl of a wolf, in the Mistwood..."
        # talk:80001501:"I suppose he must still be skulking about..."
        # talk:80001502:"Mmm, I know. Why not meet him for yourself?"
        # talk:80001503:"Next time you hear the wolf's howl, make this signal right under the source."
        # talk:80001504:"Oh, don't fret, there is nothing to fear."
        # talk:80001505:"I just have an inkling the two of you might hit it off."
        def WhilePaused():
            RequestAnimation(20041, -1)
        assert t800003500_x76(text2=80001500, mode4=1)
    """State 1"""
    SetEventFlag(35009270, FlagState.On)
    """State 2"""
    Quit()
    """Unused"""
    """State 8"""
    return 0

def t800003500_x11():
    """State 0,1"""
    SetEventFlag(1042362712, FlagState.On)
    """State 2"""
    return 0

def t800003500_x12():
    """State 0,1"""
    if not GetEventFlag(1042369308):
        """State 2,7"""
        # talk:80000100:"You're a Tarnished, I can see it."
        # talk:80000101:"And I can also see..."
        # talk:80000102:"That you're not after my throat."
        # talk:80000103:"Then why not purchase a little something?"
        # talk:80000104:"I am Kalé. Purveyor of fine goods."
        assert t800003500_x76(text2=80000100, mode4=1)
        """State 10"""
        assert t800003500_x11()
        """State 5"""
        SetEventFlag(1042369308, FlagState.On)
        """State 6"""
        SetEventFlag(1042369302, FlagState.On)
    elif GetEventFlag(1042362712):
        """State 3,8"""
        assert t800003500_x16()
    else:
        """State 4,9"""
        assert t800003500_x15()
    """State 11"""
    return 0

def t800003500_x13():
    """State 0,1"""
    assert t800003500_x12()
    """State 2"""
    assert t800003500_x14()
    """State 3"""
    return 0

def t800003500_x14():
    """State 0,19"""
    SetEventFlag(1042369306, FlagState.Off)
    """State 20"""
    SetEventFlag(1042369307, FlagState.Off)
    """State 1"""
    ClearPreviousMenuSelection()
    ClearTalkActionState()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 27"""
        assert t800003500_x19()
        """State 29"""
        assert t800003500_x43()
        """State 3"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000011:"Sell"
        AddTalkListData(2, 20000011, -1)
        # action:28000002:"About Kalé"
        AddTalkListDataIf(GetEventFlag(1042369319), 3, 28000002, -1)
        # action:28000004:"Talk"
        AddTalkListDataIf(GetEventFlag(1042369321), 3, 28000004, -1)
        # action:28000005:"Talk"
        AddTalkListDataIf(GetEventFlag(1042369322), 3, 28000005, -1)
        # action:28000014:"About the howling in Mistwood"
        AddTalkListDataIf(GetEventFlag(1042369320), 4, 28000014, -1)
        # action:28000015:"About Blaidd"
        AddTalkListDataIf(GetEventFlag(1042369325), 4, 28000015, -1)
        # goods:8500:Crafting Kit
        # action:28000003:"Recommendation"
        AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, 8500, CompareType.NotEqual, 1, False), 5,
                          28000003, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6"""
            # goods:8500:Crafting Kit
            if ComparePlayerInventoryNumber(ItemType.Goods, 8500, CompareType.GreaterOrEqual, 1, False):
                """State 13"""
                pass
            else:
                """State 14,12"""
                SetEventFlag(1042369306, FlagState.On)
            """State 10"""
            OpenRegularShop(100500, 100524)
            RecordPlayLog(5)
            """State 24"""
            call = t800003500_x17()
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 18"""
            # goods:8500:Crafting Kit
            if ComparePlayerInventoryNumber(ItemType.Goods, 8500, CompareType.GreaterOrEqual, 1, False):
                """State 15,17"""
                SetEventFlag(1042369307, FlagState.On)
            else:
                """State 16"""
                pass
        elif GetTalkListEntryResult() == 2:
            """State 7,11"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 3:
            """State 8,25"""
            assert t800003500_x18()
        elif GetTalkListEntryResult() == 4:
            """State 23,30"""
            assert t800003500_x44()
        elif GetTalkListEntryResult() == 5:
            """State 21,28"""
            # talk:80000800:"You know, if you can spare the runes,"
            # talk:80000801:"you should buy yourself a crafting kit."
            # talk:80000802:"A crafting kit allows you to make basic items on your own."
            # talk:80000803:"Essential really, if you intend to survive out here for any duration."
            # talk:80000804:"The kit costs a bundle, and I admit, I do take my cut."
            # talk:80000805:"But the important thing is that you survive. Every customer counts, after all."
            assert t800003500_x76(text2=80000800, mode4=1)
            """State 22"""
            SetEventFlag(1042369314, FlagState.On)
        else:
            """State 9,26"""
            assert t800003500_x20()
            """State 31"""
            return 0

def t800003500_x15():
    """State 0,1"""
    if not GetEventFlag(1042369311) and not GetEventFlag(4707):
        """State 2,4"""
        # talk:80000300:"Wait, weren't you...?"
        # talk:80000301:"Well, you're back. Care to buy something?"
        assert t800003500_x76(text2=80000300, mode4=1)
    else:
        """State 3,5"""
        # talk:80000400:"Ah, it's you again."
        # talk:80000401:"Always a pleasure. Care to purchase anything?"
        assert t800003500_x76(text2=80000400, mode4=1)
    """State 6"""
    assert t800003500_x11()
    """State 7"""
    return 0

def t800003500_x16():
    """State 0,1"""
    # talk:80000200:"What is it? Still going to purchase something?"
    assert t800003500_x76(text2=80000200, mode4=1)
    """State 2"""
    return 0

def t800003500_x17():
    """State 0"""
    assert DidYouDoSomethingInTheMenu(0)
    """State 12"""
    if not GetEventFlag(1042362713):
        """State 1,11"""
        SetEventFlag(1042362713, FlagState.On)
        """State 3"""
        if not GetEventFlag(1042369309):
            """State 4,7"""
            SetEventFlag(1042369309, FlagState.On)
        elif not GetEventFlag(1042369310):
            """State 5,8"""
            SetEventFlag(1042369310, FlagState.On)
        else:
            """State 6,9"""
            SetEventFlag(1042369311, FlagState.On)
    else:
        """State 2"""
        pass
    """State 10"""
    Quit()
    """Unused"""
    """State 13"""
    return 0

def t800003500_x18():
    """State 0,1"""
    if GetEventFlag(1042369319):
        """State 2,9"""
        # talk:80000700:"I am of a nomadic people."
        # talk:80000701:"Selling wares as I travel."
        # talk:80000702:"The land has been tainted by madness since the shattering of the Elden Ring."
        # talk:80000703:"It's only Tarnished like yourself who keep things from drying up entirely."
        # talk:80000704:"Let's say you're a very welcome customer."
        assert t800003500_x76(text2=80000700, mode4=1)
        """State 5"""
        SetEventFlag(1042369313, FlagState.On)
        """State 6"""
        SetEventFlag(1042362714, FlagState.On)
    elif GetEventFlag(1042369321):
        """State 3,10"""
        # talk:80001000:"There are others of my people who yet survive in these lands."
        # talk:80001001:"If the mood takes you when you meet one, then offer them some trade, won't you?"
        # talk:80001002:"My people, wanderers all, have long been spurned by the grace of gold."
        # talk:80001003:"Which is why we cannot settle, but instead are forced into this pitiful, unceasing journey."
        # talk:80001004:"But thanks to that, things are not so different for us now, though the Elden Ring is shattered."
        # talk:80001005:"I think this makes us kindred spirits of sorts."
        # talk:80001006:"Your people, the Tarnished, and mine."
        assert t800003500_x76(text2=80001000, mode4=1)
        """State 7"""
        SetEventFlag(1042369315, FlagState.On)
    else:
        """State 4,11"""
        # talk:80001200:"Perhaps you don't need to hear this, but..."
        # talk:80001201:"See that no harm comes to my kin."
        # talk:80001202:"We have a saying, we wanderers."
        # talk:80001203:"Lament not your solitude. Expect no sympathy. No regard. Nothing."
        # talk:80001204:"But if anyone dares harm us, show them no mercy."
        # talk:80001205:"That is our code, so to speak."
        # talk:80001206:"Just the way we are. Deeply... unforgiving."
        assert t800003500_x76(text2=80001200, mode4=1)
        """State 8"""
        SetEventFlag(1042369317, FlagState.On)
    """State 12"""
    return 0

def t800003500_x19():
    """State 0,1"""
    SetEventFlag(1042369319, FlagState.Off)
    SetEventFlag(1042369321, FlagState.Off)
    SetEventFlag(1042369322, FlagState.Off)
    """State 2"""
    if not GetEventFlag(1042369313):
        """State 3"""
        SetEventFlag(1042369319, FlagState.On)
    elif GetEventFlag(1042369313) and not GetEventFlag(1042362714) and not GetEventFlag(1042369315):
        """State 4"""
        SetEventFlag(1042369321, FlagState.On)
    elif GetEventFlag(1042369315) and not GetEventFlag(1042369317):
        """State 5"""
        SetEventFlag(1042369322, FlagState.On)
    else:
        """State 6"""
        pass
    """State 7"""
    return 0

def t800003500_x20():
    """State 0,1"""
    if GetEventFlag(1042369306) and GetEventFlag(1042369307) and GetEventFlag(1042369314):
        """State 2,4"""
        # talk:80000900:"I'm glad you took my warning to heart."
        # talk:80000901:"You've made an excellent choice."
        assert t800003500_x76(text2=80000900, mode4=1)
    else:
        """State 3,5"""
        assert t800003500_x26()
    """State 6"""
    return 0

def t800003500_x21():
    """State 0,1"""
    assert t800003500_x22()
    """State 2"""
    assert t800003500_x23()
    """State 3"""
    return 0

def t800003500_x22():
    """State 0,1"""
    if not GetEventFlag(1037429255) and not GetEventFlag(1042369311):
        """State 2,7"""
        # talk:80003100:"We meet again, I see."
        # talk:80003101:"It's me, Kalé."
        # talk:80003102:"Thought I'd set up shop here for a time."
        # talk:80003103:"Right then. Care to purchase anything?"
        assert t800003500_x76(text2=80003100, mode4=1)
        """State 11"""
        Label('L0')
        assert t800003500_x11()
        """State 6"""
        SetEventFlag(1037429255, FlagState.On)
    elif not GetEventFlag(1037429255) and GetEventFlag(1042369311):
        """State 3,8"""
        # talk:80003000:"Ah, good to see you."
        # talk:80003001:"I knew leaving the sign would be worth the trouble."
        # talk:80003002:"Thought I'd set up shop here for a time."
        # talk:80003003:"A pleasure, as ever. Care to purchase anything?"
        assert t800003500_x76(text2=80003000, mode4=1)
        Goto('L0')
    elif GetEventFlag(1042362712):
        """State 4,9"""
        assert t800003500_x16()
    else:
        """State 5,10"""
        assert t800003500_x15()
    """State 12"""
    return 0

def t800003500_x23():
    """State 0,13"""
    SetEventFlag(1037429258, FlagState.Off)
    """State 1"""
    ClearPreviousMenuSelection()
    ClearTalkActionState()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 18"""
        assert t800003500_x27()
        """State 3"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000011:"Sell"
        AddTalkListData(2, 20000011, -1)
        # action:28000013:""
        AddTalkListDataIf(GetEventFlag(1037429264), 3, 28000013, -1)
        # action:28000008:""
        AddTalkListDataIf(GetEventFlag(1037429265), 3, 28000008, -1)
        # action:28000009:""
        AddTalkListDataIf(GetEventFlag(1037429266), 3, 28000009, -1)
        # action:28000010:""
        AddTalkListDataIf(GetEventFlag(1037429267), 3, 28000010, -1)
        # goods:1200:Gold-Pickled Fowl Foot
        AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, 1200, CompareType.GreaterOrEqual, 1, False),
                          4, 28000000, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6,11"""
            OpenRegularShop(100625, 100649)
            """State 14"""
            call = t800003500_x17()
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 7,12"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 3:
            """State 8,15"""
            assert t800003500_x24()
        elif GetTalkListEntryResult() == 4:
            """State 9,16"""
            assert t800003500_x25()
        else:
            """State 10,17"""
            assert t800003500_x34()
            """State 19"""
            return 0

def t800003500_x24():
    """State 0,1"""
    if GetEventFlag(1037429264):
        """State 2,10"""
        # talk:80003200:"Have you seen a crow around here by any chance?"
        # talk:80003201:"You know, a burial crow, with a letter fastened to its claw?"
        # talk:80003202:"Well, if you do set eyes upon it, I'll buy that letter from you, no question."
        # talk:80003203:"I'd give you a generous sum for it, of course."
        assert t800003500_x76(text2=80003200, mode4=1)
        """State 6"""
        SetEventFlag(1037429260, FlagState.On)
    elif GetEventFlag(1037429265):
        """State 3,11"""
        # talk:80003400:"So, about the letter you brought me..."
        # talk:80003401:"It's just as I suspected, it features a cryptogram of my people."
        # talk:80003402:"And I'm sure it's come from wherever the Great Caravan disappeared to."
        # talk:80003403:"This could be my chance to get close to it."
        # talk:80003404:"Thanks to you."
        assert t800003500_x76(text2=80003400, mode4=1)
        """State 7"""
        SetEventFlag(1037429261, FlagState.On)
    elif GetEventFlag(1037429266):
        """State 4,12"""
        # talk:80003600:"I've always preferred my own company, to that of other people's..."
        # talk:80003601:"And I don't have any burning questions I wish to ask my ancestors..."
        # talk:80003602:"But there's something I need to know."
        # talk:80003603:"My roots."
        # talk:80003604:"I want to know who I am. Where I came from. Where I'm headed."
        assert t800003500_x76(text2=80003600, mode4=1)
        """State 8"""
        SetEventFlag(1037429262, FlagState.On)
    else:
        """State 5,13"""
        # talk:80003500:"Once I decipher that cryptogram, I'll be packing up shop again."
        # talk:80003501:"Don't worry, I'll leave a sign that shows where I've gone."
        # talk:80003502:"With any luck, I'll see you there, eh."
        assert t800003500_x76(text2=80003500, mode4=1)
        """State 9"""
        SetEventFlag(1037429263, FlagState.On)
    """State 14"""
    return 0

def t800003500_x25():
    """State 0,8"""
    call = t800003500_x45(action1=28001001)
    if call.Get() == 0:
        """State 2,1"""
        # goods:1200:Gold-Pickled Fowl Foot
        PlayerEquipmentQuantityChange(ItemType.Goods, 1200, -1)
        """State 4"""
        ChangePlayerStat(PlayerStat.RunesCollected, ChangeType.Add, 2000)
        """State 5"""
        SetEventFlag(1037429256, FlagState.On)
        """State 7"""
        SetEventFlag(1037422710, FlagState.On)
        """State 6"""
        SetEventFlag(1037429258, FlagState.On)
        """State 9"""
        # talk:80003300:"My thanks. I've been wanting to get my hands on this."
        assert t800003500_x76(text2=80003300, mode4=1)
    elif call.Done():
        """State 3"""
        pass
    """State 10"""
    return 0

def t800003500_x26():
    """State 0,1"""
    if DidYouDoSomethingInTheMenu(0):
        """State 2,4"""
        # talk:80000600:"Good-bye. Nice to do business."
        assert t800003500_x76(text2=80000600, mode4=1)
    else:
        """State 3,5"""
        # talk:80000500:"Good-bye for now."
        assert t800003500_x76(text2=80000500, mode4=1)
    """State 6"""
    return 0

def t800003500_x27():
    """State 0,2"""
    SetEventFlag(1037429264, FlagState.Off)
    SetEventFlag(1037429265, FlagState.Off)
    SetEventFlag(1037429266, FlagState.Off)
    SetEventFlag(1037429267, FlagState.Off)
    """State 1"""
    # goods:1200:Gold-Pickled Fowl Foot
    if ComparePlayerInventoryNumber(ItemType.Goods, 1200, CompareType.NotEqual, 1, False) and not GetEventFlag(1037429256):
        """State 3"""
        SetEventFlag(1037429264, FlagState.On)
    elif not GetEventFlag(1037422710) and GetEventFlag(1037429256) and not GetEventFlag(1037429261):
        """State 4"""
        SetEventFlag(1037429265, FlagState.On)
    elif GetEventFlag(1037429261) and not GetEventFlag(1037429262):
        """State 5"""
        SetEventFlag(1037429266, FlagState.On)
    elif GetEventFlag(1037429262) and GetEventFlag(62200):
        """State 6"""
        SetEventFlag(1037429267, FlagState.On)
    else:
        """State 7"""
        pass
    """State 8"""
    return 0

def t800003500_x28():
    """State 0,1"""
    assert t800003500_x29()
    """State 2"""
    assert t800003500_x30()
    """State 3"""
    return 0

def t800003500_x29():
    """State 0,1"""
    if not GetEventFlag(11009305):
        """State 2,6"""
        # talk:80005000:"Ah, good to see you."
        # talk:80005001:"I knew leaving the sign would be worth the trouble."
        # talk:80005002:"The shop is all set up."
        # talk:80005003:"A pleasure as ever. Care to purchase anything?"
        assert t800003500_x76(text2=80005000, mode4=1)
        """State 7"""
        assert t800003500_x11()
        """State 5"""
        SetEventFlag(11009305, FlagState.On)
    elif GetEventFlag(1042362712):
        """State 3,8"""
        assert t800003500_x16()
    else:
        """State 4,9"""
        assert t800003500_x15()
    """State 10"""
    return 0

def t800003500_x30():
    """State 0,13"""
    SetEventFlag(11009309, FlagState.Off)
    """State 1"""
    ClearPreviousMenuSelection()
    ClearTalkActionState()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 18"""
        assert t800003500_x36()
        """State 3"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000011:"Sell"
        AddTalkListData(2, 20000011, -1)
        # action:28000011:""
        AddTalkListDataIf(GetEventFlag(11009311), 3, 28000011, -1)
        # action:28000012:""
        AddTalkListDataIf(GetEventFlag(11009312), 3, 28000012, -1)
        # goods:1210:Exalted Flesh
        AddTalkListDataIf(ComparePlayerInventoryNumber(ItemType.Goods, 1210, CompareType.GreaterOrEqual, 1, False),
                          4, 28000001, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 4"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 5"""
        if GetTalkListEntryResult() == 1:
            """State 6,11"""
            OpenRegularShop(100650, 100674)
            """State 14"""
            call = t800003500_x17()
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 7,12"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 3:
            """State 8,16"""
            assert t800003500_x33()
        elif GetTalkListEntryResult() == 4:
            """State 9,15"""
            assert t800003500_x31()
        else:
            """State 10,17"""
            assert t800003500_x35()
            """State 19"""
            return 0

def t800003500_x31():
    """State 0,13"""
    call = t800003500_x45(action1=28001002)
    if call.Get() == 0:
        """State 2,1"""
        # goods:1210:Exalted Flesh
        PlayerEquipmentQuantityChange(ItemType.Goods, 1210, -1)
        """State 4"""
        ChangePlayerStat(PlayerStat.RunesCollected, ChangeType.Add, 2000)
        """State 5"""
        SetEventFlag(11009306, FlagState.On)
        """State 6"""
        SetEventFlag(11009309, FlagState.On)
        """State 14"""
        # talk:80005200:"Where...did you find this letter?"
        assert t800003500_x76(text2=80005200, mode4=1)
        """State 7"""
        ClearTalkListData()
        """State 8"""
        AddTalkListData(1, 28001003, -1)
        """State 9"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 10"""
        if GetTalkListEntryResult() == 1:
            """State 11,15"""
            assert t800003500_x32()
        else:
            """State 12"""
            pass
    elif call.Done():
        """State 3"""
        pass
    """State 16"""
    return 0

def t800003500_x32():
    """State 0,2"""
    # talk:80005300:"I can't imagine how it ended up there..."
    # talk:80005301:"But the well might just lead under the capital."
    # talk:80005302:"To the spot indicated by the cryptogram from the letter."
    # talk:80005303:"Seems like an odd place for the Great Caravan..."
    # talk:80005304:"But no amount of thinking will change anything. I'll be heading straight there, after some preparation."
    # talk:80005305:"Once again, I find myself in your debt."
    # talk:80005306:"Take this, as a token of my appreciation."
    # talk:80005307:"It's not from my usual stock, but something rather more special."
    assert t800003500_x76(text2=80005300, mode4=1)
    """State 1"""
    SetEventFlag(11009307, FlagState.On)
    """State 3"""
    # lot:100420:Glowstone
    assert t800003500_x49(lot1=100420)
    """State 4"""
    # talk:80005310:"I hope you can join me at the Great Caravan, in fact."
    # talk:80005311:"Who knows what wonders there might be to trade?"
    assert t800003500_x76(text2=80005310, mode4=1)
    """State 5"""
    return 0

def t800003500_x33():
    """State 0,1"""
    if GetEventFlag(11009311):
        """State 2,5"""
        # talk:80005100:"Oh yes, about the cryptogram from the letter..."
        # talk:80005101:"I think it's pointing here, underneath the capital."
        # talk:80005102:"But I'm perplexed as to the path to take down there."
        # talk:80005103:"Well, the journey can wait, I suppose."
        # talk:80005104:"I'll settle here for the time being, and start looking into it."
        assert t800003500_x76(text2=80005100, mode4=1)
        """State 4"""
        SetEventFlag(11009310, FlagState.On)
    else:
        """State 3,6"""
        assert t800003500_x32()
    """State 7"""
    return 0

def t800003500_x34():
    """State 0,1"""
    if GetEventFlag(1037429258):
        """State 2,4"""
        # talk:80000600:"Good-bye. Nice to do business."
        assert t800003500_x76(text2=80000600, mode4=1)
    else:
        """State 3,5"""
        assert t800003500_x26()
    """State 6"""
    return 0

def t800003500_x35():
    """State 0,1"""
    if GetEventFlag(11009309):
        """State 2,4"""
        # talk:80000600:"Good-bye. Nice to do business."
        assert t800003500_x76(text2=80000600, mode4=1)
    else:
        """State 3,5"""
        assert t800003500_x26()
    """State 6"""
    return 0

def t800003500_x36():
    """State 0,1"""
    SetEventFlag(11009311, FlagState.Off)
    SetEventFlag(11009312, FlagState.Off)
    """State 2"""
    if not GetEventFlag(11009310):
        """State 3"""
        SetEventFlag(11009311, FlagState.On)
    elif GetEventFlag(11009306) and not GetEventFlag(11009307):
        """State 4"""
        SetEventFlag(11009312, FlagState.On)
    else:
        """State 5"""
        pass
    """State 6"""
    return 0

def t800003500_x37():
    """State 0,1"""
    if not GetEventFlag(35009255):
        """State 2,10"""
        # talk:80005400:"Ah, you, is it..."
        # talk:80005401:"Did you see? What they did to my ancestors?"
        # talk:80005402:"The whole clan, buried alive. Sick. Maddened. Husks of themselves."
        # talk:80005403:"Have you heard their moans? They're hardly human anymore."
        # talk:80005404:"They think we worship the Three Fingers? That we called the maddening sickness down upon them?"
        # talk:80005405:"Well. If that's what they expect from us, then that's what they shall get from us! "
        # talk:80005406:"The world of grace and its people should have been content to see us sink between the cracks."
        # talk:80005407:"But to have intruded upon our solace... Having broken us upon their whims..."
        # talk:80005408:"I'll never forgive any of you."
        assert t800003500_x76(text2=80005400, mode4=1)
        """State 6"""
        SetEventFlag(35009255, FlagState.On)
    elif not GetEventFlag(35009256):
        """State 3,11"""
        # talk:80005500:"I'm sorry, but we won't be trading any longer."
        # talk:80005501:"And...I think it's time we parted ways."
        # talk:80005502:"Guided by grace, you seek to become Elden Lord."
        # talk:80005503:"I don't want anything to do with you Tarnished lot any more."
        assert t800003500_x76(text2=80005500, mode4=1)
        """State 7"""
        SetEventFlag(35009256, FlagState.On)
    elif not GetEventFlag(35009257):
        """State 4,12"""
        # talk:80005600:"I should apologise to you."
        # talk:80005601:"It's my fault that we stumbled into this mess."
        # talk:80005602:"I'm sorry."
        assert t800003500_x76(text2=80005600, mode4=1)
        """State 8"""
        SetEventFlag(35009257, FlagState.On)
    else:
        """State 5,13"""
        # talk:80005700:"I'm sorry, but we won't be trading any longer."
        # talk:80005701:"I think it's time we parted ways."
        assert t800003500_x76(text2=80005700, mode4=1)
        """State 9"""
        SetEventFlag(35009255, FlagState.On)
    """State 14"""
    return 0

def t800003500_x38():
    """State 0,1"""
    if not GetEventFlag(35009254):
        """State 2,5"""
        # talk:80005800:"Wait, what's that?"
        # talk:80005801:"That burn..."
        # talk:80005802:"You've inherited the flame of frenzy!"
        # talk:80005803:"Oh, that's it... That's what I need..."
        # talk:80005804:"To melt away the curses, suffering, and despair. And the Order, entire."
        # talk:80005805:"The yellow flame of chaos..."
        assert t800003500_x76(text2=80005800, mode4=1)
        """State 4"""
        SetEventFlag(35009254, FlagState.On)
    else:
        """State 3,6"""
        # talk:80005900:"Oh, that's it... That's what I need..."
        # talk:80005901:"To melt away the curses, suffering, and despair. And the Order, entire."
        # talk:80005902:"The yellow flame of chaos..."
        assert t800003500_x76(text2=80005900, mode4=1)
    """State 7"""
    return 0

def t800003500_x39(val6=10, z5=12):
    """State 0"""
    while True:
        """State 3"""
        SetEventFlag(35002710, FlagState.Off)
        if GetEventFlag(4703):
            break
        elif not GetEventFlag(35002710) and GetDistanceToPlayer() < val6:
            """State 1"""
            SetEventFlag(35002710, FlagState.On)
            """State 4"""
            # talk:80007000:"O Three Fingers, throw wide the door."
            # talk:80007001:"Please, bestow unto me the yellow flame of chaos."
            # talk:80007002:"A frenzied flame to melt away the curses, suffering, and despair. And the Order, entire."
            # talk:80007003:"May chaos take the world."
            # talk:80007004:"May chaos take the world."
            assert t800003500_x77(text1=80007000, mode3=1) and GetCurrentStateElapsedTime() > 35
    """State 2"""
    Quit()
    """Unused"""
    """State 5"""
    return 0

def t800003500_x40():
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6000:"Talk"
        call = t800003500_x46(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000,
                              flag4=6000)
        if call.Done():
            break
        elif GetEventFlag(1042362715) and not GetEventFlag(1042362716):
            """State 1,2"""
            SetEventFlag(1042362716, FlagState.On)
            """State 4"""
            # talk:80080100:"What's the matter with you?"
            # talk:80080101:"Have you gone mad?"
            assert t800003500_x77(text1=80080100, mode3=1)
    """State 5"""
    return 0

def t800003500_x41():
    """State 0,1"""
    if not GetEventFlag(1042362711) and not GetEventFlag(1042362716):
        """State 2,6"""
        SetEventFlag(1042362711, FlagState.On)
        """State 10"""
        # talk:80080000:"Urgh!"
        assert t800003500_x77(text1=80080000, mode3=1)
    elif GetEventFlag(1042362711) and not GetEventFlag(1042362716):
        """State 3,8"""
        SetEventFlag(1042362716, FlagState.On)
        """State 11"""
        # talk:80080100:"What's the matter with you?"
        # talk:80080101:"Have you gone mad?"
        assert t800003500_x77(text1=80080100, mode3=1)
    elif not GetEventFlag(1042362711) and GetEventFlag(1042362716):
        """State 4,9"""
        SetEventFlag(1042362711, FlagState.On)
        """State 12"""
        # talk:80080000:"Urgh!"
        assert t800003500_x77(text1=80080000, mode3=1)
    else:
        """State 5"""
        """State 7"""
        pass
    """State 13"""
    return 0

def t800003500_x42():
    """State 0,1"""
    if not GetEventFlag(1042362711):
        """State 2,5"""
        SetEventFlag(1042362711, FlagState.On)
        """State 7"""
        # talk:80081000:"<takes damage>"
        assert t800003500_x77(text1=80081000, mode3=1)
    elif not GetEventFlag(1042362716):
        """State 3,6"""
        SetEventFlag(1042362716, FlagState.On)
        """State 8"""
        # talk:80081100:"So you're just like the others?"
        # talk:80081101:"Another would-be oppressor to my people."
        assert t800003500_x77(text1=80081100, mode3=1)
    else:
        """State 4"""
        pass
    """State 9"""
    return 0

def t800003500_x43():
    """State 0,1"""
    SetEventFlag(1042369320, FlagState.Off)
    SetEventFlag(1042369325, FlagState.Off)
    """State 2"""
    if GetEventFlag(1045379206) and not GetEventFlag(1045379205) and not GetEventFlag(1042369328):
        """State 3"""
        SetEventFlag(1042369320, FlagState.On)
    elif GetEventFlag(1045379205) and GetEventFlag(1042369328) and not GetEventFlag(1042369329):
        """State 4"""
        SetEventFlag(1042369325, FlagState.On)
    else:
        """State 5"""
        pass
    """State 6"""
    return 0

def t800003500_x44():
    """State 0,1"""
    if GetEventFlag(1042369320):
        """State 2,10"""
        # talk:80001500:"The howl of a wolf, in the Mistwood..."
        # talk:80001501:"I suppose he must still be skulking about..."
        # talk:80001502:"Mmm, I know. Why not meet him for yourself?"
        # talk:80001503:"Next time you hear the wolf's howl, make this signal right under the source."
        # talk:80001504:"Oh, don't fret, there is nothing to fear."
        # talk:80001505:"I just have an inkling the two of you might hit it off."
        assert t800003500_x76(text2=80001500, mode4=1)
        """State 4"""
        SetEventFlag(1042369328, FlagState.On)
        if not GetEventFlag(60830):
            """State 6,9"""
            SetEventFlag(60830, FlagState.On)
            """State 8"""
            # gesture:73:Finger Snap
            AcquireGesture(73)
            assert GetCurrentStateElapsedTime() > 1
        else:
            """State 7"""
            pass
    else:
        """State 3,11"""
        # talk:80001700:"Oh, then you met Blaidd, did you?"
        # talk:80001701:"Wonderful. I'm glad I pointed you in his direction."
        # talk:80001702:"He's boorish, blunt, and couldn't find his nose with both hands, but he's a good egg."
        # talk:80001703:"I think the two of you are sure to find the best in one another."
        assert t800003500_x76(text2=80001700, mode4=1)
        """State 5"""
        SetEventFlag(1042369329, FlagState.On)
    """State 12"""
    return 0

def t800003500_x45(action1=_):
    """State 0,1"""
    OpenGenericDialog(DialogBoxType.CenterBottom2, action1, DialogResult.Leave, DialogBoxStyle.Unk, 2)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    if GetGenericDialogButtonResult() == DialogResult.Left:
        """State 3"""
        return 0
    else:
        """State 4"""
        return 1

def t800003500_x46(actionbutton1=6000, flag5=6001, flag9=6000, flag10=6000, flag11=6000, flag12=6000, flag4=6000):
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

def t800003500_x47():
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

def t800003500_x48():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t800003500_x49(lot1=100420):
    """State 0,1"""
    # lot:100420:Glowstone
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t800003500_x50(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t800003500_x66()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t800003500_x47()
    else:
        """State 4,7"""
        call = t800003500_x79()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t800003500_x47()
    """State 9"""
    return 0

def t800003500_x51():
    """State 0,1"""
    assert t800003500_x47()
    """State 2"""
    return 0

def t800003500_x52(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t800003500_x69(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t800003500_x68()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t800003500_x53(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t800003500_x56(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t800003500_x60(val1=val1, z1=z1)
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
            call = t800003500_x62(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t800003500_x73() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t800003500_x58(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t800003500_x54(val2=10, val3=12):
    """State 0,1"""
    call = t800003500_x64(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t800003500_x50(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t800003500_x55(flag1=6000, val2=10, val3=12):
    """State 0,8"""
    assert t800003500_x81()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t800003500_x67()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t800003500_x47()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t800003500_x56(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t800003500_x57(machine1=2000, val7=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t800003500_x46(actionbutton1=actionbutton1, flag5=flag5, flag9=6000, flag10=6000, flag11=6000,
                flag12=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800003500_x57(machine1=_, val7=_):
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

def t800003500_x58(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t800003500_x47()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t800003500_x59()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t800003500_x74()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t800003500_x59():
    """State 0,1"""
    assert t800003500_x57(machine1=1101, val7=1101)
    """State 2"""
    return 0

def t800003500_x60(val1=5, z1=1):
    """State 0,2"""
    assert t800003500_x70()
    """State 1"""
    call = t800003500_x61()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t800003500_x72()
    """State 4"""
    return 0

def t800003500_x61():
    """State 0,1"""
    assert t800003500_x57(machine1=1000, val7=1000)
    """State 2"""
    return 0

def t800003500_x62(val5=12):
    """State 0,1"""
    call = t800003500_x63()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t800003500_x73()
    """State 3"""
    return 0

def t800003500_x63():
    """State 0,1"""
    assert t800003500_x57(machine1=1100, val7=1100)
    """State 2"""
    return 0

def t800003500_x64(val2=10, val3=12):
    """State 0,5"""
    assert t800003500_x81()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t800003500_x65()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t800003500_x75()
    """Unused"""
    """State 6"""
    return 0

def t800003500_x65():
    """State 0,2"""
    call = t800003500_x57(machine1=1102, val7=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t800003500_x66():
    """State 0,1"""
    assert t800003500_x57(machine1=1001, val7=1001)
    """State 2"""
    return 0

def t800003500_x67():
    """State 0,1"""
    assert t800003500_x57(machine1=1103, val7=1103)
    """State 2"""
    return 0

def t800003500_x68():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t800003500_x69(flag1=6000, flag2=6000, flag3=6000, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t800003500_x53(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t800003500_x55(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t800003500_x54(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t800003500_x80() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t800003500_x70():
    """State 0,1"""
    assert t800003500_x71()
    """State 2"""
    return 0

def t800003500_x71():
    """State 0,1"""
    assert t800003500_x57(machine1=1104, val7=1104)
    """State 2"""
    return 0

def t800003500_x72():
    """State 0,1"""
    call = t800003500_x57(machine1=1201, val7=1201)
    if call.Get() == 1:
        """State 2"""
        assert t800003500_x51()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800003500_x73():
    """State 0,1"""
    call = t800003500_x57(machine1=1300, val7=1300)
    if call.Get() == 1:
        """State 2"""
        assert t800003500_x51()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800003500_x74():
    """State 0,1"""
    call = t800003500_x57(machine1=1301, val7=1301)
    if call.Get() == 1:
        """State 2"""
        assert t800003500_x51()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800003500_x75():
    """State 0,1"""
    call = t800003500_x57(machine1=1302, val7=1302)
    if call.Get() == 1:
        """State 2"""
        assert t800003500_x51()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t800003500_x76(text2=_, mode4=1):
    """State 0,4"""
    assert t800003500_x48() and CheckSpecificPersonTalkHasEnded(0)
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

def t800003500_x77(text1=_, mode3=1):
    """State 0,4"""
    assert t800003500_x78() and CheckSpecificPersonTalkHasEnded(0)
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

def t800003500_x78():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t800003500_x79():
    """State 0,1"""
    assert t800003500_x57(machine1=1002, val7=1002)
    """State 2"""
    return 0

def t800003500_x80():
    """State 0,1"""
    assert t800003500_x47()
    """State 2"""
    return 0

def t800003500_x81():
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

