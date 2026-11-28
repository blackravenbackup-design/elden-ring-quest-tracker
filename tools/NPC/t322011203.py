# -*- coding: utf-8 -*-
def t322011203_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t322011203_x63(flag1=4123, flag2=4121, flag3=4122, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    Quit()

def t322011203_1000():
    """State 0,2,3"""
    assert t322011203_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t322011203_1001():
    """State 0,2,3"""
    assert t322011203_x1()
    """State 1"""
    EndMachine(1001)
    Quit()

def t322011203_1101():
    """State 0,2,3"""
    assert t322011203_x2()
    """State 1"""
    EndMachine(1101)
    Quit()

def t322011203_1102():
    """State 0,2,3"""
    t322011203_x3()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t322011203_1103():
    """State 0,2,3"""
    assert t322011203_x4()
    """State 1"""
    EndMachine(1103)
    Quit()

def t322011203_2000():
    """State 0,2,3"""
    assert t322011203_x5()
    """State 1"""
    EndMachine(2000)
    Quit()

def t322011203_x0():
    """State 0,1"""
    if GetEventFlag(4125):
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t322011203_x6()
    elif GetEventFlag(4126):
        """State 4"""
        def WhilePaused():
            RequestAnimation(90310, -1)
        assert t322011203_x7()
    elif GetEventFlag(4128):
        """State 5"""
        assert t322011203_x8()
    elif GetEventFlag(4129):
        """State 6"""
        assert t322011203_x48()
    else:
        """State 2"""
        pass
    """State 7"""
    return 0

def t322011203_x1():
    """State 0,1,2,3"""
    return 0

def t322011203_x2():
    """State 0,1"""
    if not GetEventFlag(12032710):
        """State 3"""
        # talk:32290000:" "
        assert t322011203_x89(text2=32290000, flag9=12032710, mode4=1)
    elif not GetEventFlag(12032711):
        """State 4"""
        # talk:32290010:" "
        assert t322011203_x89(text2=32290010, flag9=12032711, mode4=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t322011203_x3():
    """State 0,2"""
    if not GetEventFlag(12039152):
        """State 4"""
        # talk:32280000:"Godwyn..."
        # talk:32280001:"Is that you, dear?"
        assert t322011203_x89(text2=32280000, flag9=12039152, mode4=1)
    else:
        """State 3"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 5"""
    return 0

def t322011203_x4():
    """State 0,1"""
    if True:
        """State 3"""
        # talk:32280100:"Will your kind never stop?"
        # talk:32280101:"Ravaging...the weak?"
        assert t322011203_x90(text1=32280100, mode3=1)
    else:
        """State 2"""
        pass
    """State 4"""
    return 0

def t322011203_x5():
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(4125):
            """State 3"""
            # actionbutton:6332:"Talk"
            call = t322011203_x57(actionbutton1=6332, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                                  flag4=6000)
            if call.Done():
                break
            elif not GetEventFlag(4125):
                pass
        elif GetEventFlag(4126):
            """State 2,6"""
            call = t322011203_x54()
            if call.Done():
                break
            elif not GetEventFlag(4126):
                pass
        elif GetEventFlag(4130):
            """State 4"""
            call = t322011203_x50()
            if call.Done():
                """State 5"""
                assert t322011203_x51()
                break
            elif not GetEventFlag(4130):
                pass
        elif GetEventFlag(4128) or GetEventFlag(4129):
            """State 7"""
            call = t322011203_x55()
            if call.Done():
                break
            elif not GetEventFlag(4128) and not GetEventFlag(4129):
                pass
    """State 8"""
    return 0

def t322011203_x6():
    """State 0,1"""
    if GetEventFlag(11109006):
        """State 3"""
        assert t322011203_x10()
    else:
        """State 2"""
        assert t322011203_x9()
    """State 4"""
    return 0

def t322011203_x7():
    """State 0,1"""
    SetEventFlag(11102843, FlagState.On)
    """State 2"""
    # talk:32203000:"Finally, it is returned to its rightful place."
    # talk:32203001:"The stolen hallowbrand, of the exalted noble."
    # talk:32203002:"And now, I must bid you goodbye as well."
    # talk:32203003:"Though I ask you deliver this message to the Roundtable Hold."
    # talk:32203004:"I am Fia, Deathbed Companion."
    # talk:32203005:"Hark, Roundtable. Disturb not the Death of Godwyn, the exalted."
    # talk:32203006:"We, who humbly live in Death..."
    # talk:32203007:"Live in waiting, to one day welcome our Lord."
    # talk:32203008:"What right does anyone have to object?"
    # talk:32203009:"Our Lord will rise. The Lord of the many, and the meek."
    assert t322011203_x87(text4=32203000, flag10=11109015, mode6=1)
    """State 3"""
    return 0

def t322011203_x8():
    """State 0,1"""
    if GetEventFlag(12039156):
        """State 3"""
        assert t322011203_x21()
    else:
        """State 2"""
        assert t322011203_x20()
    """State 4"""
    return 0

def t322011203_x9():
    """State 0,1"""
    if GetEventFlag(11109005):
        """State 3"""
        # talk:32200400:"Oh, my dear..."
        # talk:32200401:"Had a change of heart already?"
        assert t322011203_x88(text3=32200400, mode5=1)
    else:
        """State 2"""
        # talk:32200100:"Greetings, great champion called by grace."
        # talk:32200101:"I am Fia."
        # talk:32200102:"Circumstances have compelled my stay at the Roundtable Hold."
        # talk:32200103:"Great champion, would you allow me to hold you, but briefly?"
        # talk:32200104:"Perhaps you might share with me some of your lifely vigour, and your stout-heartedness."
        # talk:32200105:"Doing so will grant me the warmth of a champion."
        # talk:32200106:"And you, I am sure, will bear a baldachin's blessing."
        # talk:32200107:"Do you think it vulgar, perhaps?"
        # talk:32200108:"Where I come from, it is a sacred act."
        assert t322011203_x88(text3=32200100, mode5=1)
    """State 4"""
    assert t322011203_x11()
    """State 5"""
    return 0

def t322011203_x10():
    """State 0,1"""
    # goods:3360:Baldachin's Blessing
    if ComparePlayerInventoryNumber(ItemType.Goods, 3360, CompareType.Equal, 0, False):
        """State 4"""
        # talk:32200550:"I am pleased to see you again."
        # talk:32200551:"Would you like me to hold you, once more?"
        assert t322011203_x88(text3=32200550, mode5=1)
    else:
        """State 2"""
        # talk:32200500:"I am pleased to see you again."
        # talk:32200501:"Would you like me to hold you, once more?"
        # talk:32200502:"The blessing is still aflame in your breast, dear."
        # talk:32200503:"Would you like to be held, regardless?"
        assert t322011203_x88(text3=32200500, mode5=1)
    """State 3"""
    assert t322011203_x15()
    """State 5"""
    return 0

def t322011203_x11():
    """State 0,4"""
    ClearPreviousMenuSelection()
    """State 1"""
    ClearTalkListData()
    """State 2"""
    # action:23221000:"Let her hold you"
    AddTalkListData(1, 23221000, -1)
    # action:23221001:"Refuse"
    AddTalkListData(2, 23221001, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    """State 5"""
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 6"""
    if GetTalkListEntryResult() == 1:
        """State 10"""
        # talk:32200200:"Ah, my thanks, great champion."
        assert t322011203_x88(text3=32200200, mode5=1)
        """State 9"""
        assert t322011203_x12(val6=0)
        """State 7"""
        assert GetWhetherChrEventAnimHasEnded(10000)
    elif GetTalkListEntryResult() == 2:
        """State 8"""
        # talk:32200300:"I understand."
        # talk:32200301:"Your disdain is only natural."
        # talk:32200302:"But should you change your mind..."
        # talk:32200303:"Come pay me another visit."
        assert t322011203_x87(text4=32200300, flag10=11109005, mode6=1)
    else:
        pass
    """State 11"""
    return 0

def t322011203_x12(val6=_):
    """State 0,1"""
    SetEventFlagIf(GetEventFlag(4125), 11102845, FlagState.On)
    SetEventFlagIf(GetEventFlag(4125), 11102848, FlagState.On)
    SetEventFlagIf(GetEventFlag(4128) or GetEventFlag(4129), 12032715, FlagState.On)
    SetEventFlagIf(GetEventFlag(4128) or GetEventFlag(4129), 12032718, FlagState.On)
    call = t322011203_x13(val6=val6)
    def ExitPause():
        SetEventFlagIf(GetEventFlag(4125), 11102845, FlagState.Off)
        SetEventFlagIf(GetEventFlag(4125), 11102848, FlagState.Off)
        SetEventFlagIf(GetEventFlag(4128) or GetEventFlag(4129), 12032715, FlagState.Off)
        SetEventFlagIf(GetEventFlag(4128) or GetEventFlag(4129), 12032718, FlagState.Off)
    if call.Get() == 1:
        """State 3"""
        Label('L0')
        return 1
    elif call.Done():
        """State 2"""
        return 0
    elif ((GetEventFlag(4125) and (not GetEventFlag(11102845) or not GetEventFlag(11102848))) or (GetEventFlag(4128)
          and (not GetEventFlag(12032715) or not GetEventFlag(12032718)) and not GetEventFlag(12032720) and not
          GetEventFlag(12032723) and not GetEventFlag(12032721) and not GetEventFlag(12032719)) or (GetEventFlag(4129)
          and (not GetEventFlag(12032715) or not GetEventFlag(12032718)))):
        Goto('L0')

def t322011203_x13(val6=_):
    """State 0,3"""
    assert ((GetEventFlag(4125) and GetEventFlag(11102846) and GetEventFlag(11102849)) or ((GetEventFlag(4128)
            or GetEventFlag(4129)) and GetEventFlag(12032716) and GetEventFlag(12032719)))
    """State 1"""
    if val6 == 0:
        """State 4"""
        assert t322011203_x14()
    elif val6 == 1:
        """State 5"""
        call = t322011203_x23()
        if call.Get() == 1:
            """State 9"""
            return 1
        elif call.Done():
            pass
    elif val6 == 2:
        """State 6"""
        assert t322011203_x33()
    elif val6 == 3:
        """State 7"""
        assert t322011203_x37()
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t322011203_x14():
    """State 0,1"""
    assert GetCurrentStateElapsedTime() > 12.5
    """State 2"""
    SetEventFlag(11102844, FlagState.On)
    """State 3"""
    # talk:32200210:"You are...very warm..."
    assert t322011203_x87(text4=32200210, flag10=11109006, mode6=1)
    """State 5"""
    assert t322011203_x53()
    """State 4"""
    # talk:32200220:"What you felt light up inside you was a baldachin's blessing."
    # talk:32200221:"Though it is but a fleeting thing, I am afraid."
    # talk:32200222:"Come back to me, should you require another."
    # talk:32200223:"I will take you in my arms as often as you need."
    assert t322011203_x88(text3=32200220, mode5=1)
    """State 6"""
    return 0

def t322011203_x15():
    """State 0,4"""
    ClearPreviousMenuSelection()
    """State 1"""
    ClearTalkListData()
    """State 2"""
    # action:23221000:"Let her hold you"
    AddTalkListData(1, 23221000, -1)
    # action:23221001:"Refuse"
    AddTalkListData(2, 23221001, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    """State 5"""
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 6"""
    if GetTalkListEntryResult() == 1:
        """State 11"""
        # talk:32200600:"Now, come closer..."
        assert t322011203_x88(text3=32200600, mode5=1)
        """State 10"""
        call = t322011203_x12(val6=1)
        if call.Get() == 1:
            pass
        elif call.Done():
            """State 9"""
            # talk:32200700:"Then good day to you, my dear."
            assert t322011203_x88(text3=32200700, mode5=1)
        """State 7"""
        assert GetWhetherChrEventAnimHasEnded(10000)
    elif GetTalkListEntryResult() == 2:
        """State 8"""
        # talk:32200700:"Then good day to you, my dear."
        assert t322011203_x88(text3=32200700, mode5=1)
    else:
        pass
    """State 12"""
    return 0

def t322011203_x16():
    """State 0,1"""
    # talk:32202000:"I was known as a Deathbed Companion, where I come from."
    # talk:32202001:"After I received the warmth and lifely vigour from a number of champions,"
    # talk:32202002:"I lay with the remains of an exalted noble, to grant him another chance at life."
    # talk:32202003:"To do so is the purpose of my being."
    # talk:32202004:"But before I could bear the noble into new life,"
    # talk:32202005:"I was awakened by the guidance of grace, and chased from my birthplace."
    # talk:32202006:"Pray, be kind."
    # talk:32202007:"Despite all that, I still wish to be a Deathbed Companion."
    # talk:32202008:"So please, let me hold you like this, as often as it takes."
    assert t322011203_x87(text4=32202000, flag10=11109007, mode6=1)
    """State 2"""
    return 0

def t322011203_x17():
    """State 0,1,2"""
    # talk:32202100:"My dear..."
    # talk:32202101:"Might I ask something of you?"
    # talk:32202102:"Could you please find the owner of this dagger, and return it to them?"
    assert t322011203_x87(text4=32202100, flag10=11109008, mode6=1)
    """State 4"""
    # lot:103310:Weathered Dagger
    assert t322011203_x60(lot1=103310)
    """State 3"""
    # talk:32202110:"A certain person gave it to me, as a gift."
    # talk:32202111:"It's a very precious thing. It must have a special place in the owner's heart."
    # talk:32202112:"So I would like for the original owner to have it back, if you wouldn't mind."
    assert t322011203_x88(text3=32202110, mode5=1)
    """State 5"""
    return 0

def t322011203_x18():
    """State 0,1,2"""
    # talk:32202300:"My dear..."
    # talk:32202301:"Have you ever heard of black knifeprints?"
    # talk:32202302:"Dear Rogier likes to talk of them when abed."
    # talk:32202303:"And the ancient plot, in which the first of the Demigods was slain."
    # talk:32202304:"The black knives wielded by the assassins who committed the act,"
    # talk:32202305:"along with the impressions they made, somehow hide the truth of the conspiracy."
    # talk:32202306:"These grand affairs are hardly my forté..."
    # talk:32202307:"But dear Rogier began to weep as he spoke..."
    assert t322011203_x87(text4=32202300, flag10=11109009, mode6=1)
    """State 3"""
    return 0

def t322011203_x19():
    """State 0,1"""
    # talk:32202500:"I heard that you lent a hand to dear Rogier."
    # talk:32202501:"He seemed positively elated."
    # talk:32202502:"He must be possessed of great mental fortitude."
    # talk:32202503:"It anchors his will, and sustains him, despite his grievous wounds."
    # talk:32202504:"You truly are a champion."
    # talk:32202505:"To dear Rogier, and myself, too."
    assert t322011203_x87(text4=32202500, flag10=11109016, mode6=1)
    """State 2"""
    # lot:103320:Sacrificial Twig
    assert t322011203_x60(lot1=103320)
    """State 3"""
    return 0

def t322011203_x20():
    """State 0,1"""
    if GetEventFlag(12039155):
        """State 4"""
        # talk:32204200:"Go on, kill me."
        # talk:32204201:"You deny us, do you not?"
        # talk:32204202:"Because we deign to live in Death, and wish our Lord to rise to glory."
        assert t322011203_x88(text3=32204200, mode5=1)
    else:
        """State 3"""
        # talk:32204000:"Ah...there you are."
        # talk:32204001:"I knew you would come."
        # talk:32204002:"What is it you intend?"
        # talk:32204003:"To deny us, and our ways?"
        # talk:32204004:"Like the dogmatic brutes of the Golden Order?"
        assert t322011203_x88(text3=32204000, mode5=1)
    """State 2"""
    assert t322011203_x22()
    """State 5"""
    return 0

def t322011203_x21():
    """State 0,1"""
    SetEventFlag(12032721, FlagState.Off)
    SetEventFlag(12032724, FlagState.Off)
    assert t322011203_x12(val6=2) and GetWhetherChrEventAnimHasEnded(10000)
    """State 2"""
    return 0

def t322011203_x22():
    """State 0,4"""
    ClearPreviousMenuSelection()
    """State 1"""
    ClearTalkListData()
    """State 2"""
    # action:23221002:"That's right"
    AddTalkListData(1, 23221002, -1)
    # action:23221003:"No, I want to be held"
    AddTalkListData(2, 23221003, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    """State 5"""
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 6"""
    if GetTalkListEntryResult() == 1:
        """State 7"""
        # talk:32204100:"I see. Then you must kill me."
        # talk:32204101:"For I am the companion of Godwyn, Prince of Death."
        # talk:32204102:"I wished to be a mother to Those Who Live in Death."
        # talk:32204103:"So it is, that any loathing, any hatred that overshadows them..."
        # talk:32204104:"I must bear, as a matter of duty, with my own flesh."
        assert t322011203_x87(text4=32204100, flag10=12039155, mode6=1)
    elif GetTalkListEntryResult() == 2:
        """State 9"""
        # talk:32204300:"You are an odd one."
        # talk:32204301:"I am the guardian of Those Who Live in Death."
        # talk:32204302:"They call me a foul and rotten witch."
        # talk:32204303:"Yet you still wish to be held by me?"
        assert t322011203_x87(text4=32204300, flag10=12039156, mode6=1)
        """State 8"""
        assert t322011203_x12(val6=2) and GetWhetherChrEventAnimHasEnded(10000)
    else:
        pass
    """State 10"""
    return 0

def t322011203_x23():
    """State 0,5"""
    assert GetCurrentStateElapsedTime() > 12.5
    """State 6"""
    SetEventFlag(11102844, FlagState.On)
    """State 16"""
    # talk:32200610:"You are so...very warm..."
    assert t322011203_x88(text3=32200610, mode5=1)
    """State 17"""
    assert t322011203_x53()
    while True:
        """State 2"""
        ClearPreviousMenuSelection()
        """State 1"""
        ClearTalkListData()
        """State 8"""
        call = t322011203_x24()
        if call.Get() == 1:
            break
        elif call.Done():
            """State 3"""
            ShowShopMessage(TalkOptionsType.Regular)
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 4"""
            if GetTalkListEntryResult() == 1:
                """State 9"""
                assert t322011203_x16()
            elif GetTalkListEntryResult() == 2:
                """State 10"""
                assert t322011203_x17()
            elif GetTalkListEntryResult() == 3:
                """State 11"""
                assert t322011203_x25()
            elif GetTalkListEntryResult() == 4:
                """State 12"""
                assert t322011203_x18()
            elif GetTalkListEntryResult() == 5:
                """State 13"""
                assert t322011203_x26()
            elif GetTalkListEntryResult() == 6:
                """State 14"""
                assert t322011203_x19()
            elif GetTalkListEntryResult() == 7:
                """State 15"""
                assert t322011203_x49()
                """State 7"""
                # action:23221007:"You found a simple map.\nCheck in inventory."
                OpenGenericDialog(DialogBoxType.CenterBottom1, 23221007, DialogResult.Left, DialogBoxStyle.OrnateNoOptions,
                                  1)
                """State 19"""
                return 1
            else:
                break
    """State 18"""
    return 0

def t322011203_x24():
    """State 0,2"""
    call = t322011203_x27()
    if call.Get() == 1:
        """State 4"""
        return 1
    elif call.Done():
        """State 1"""
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 3"""
        return 0

def t322011203_x25():
    """State 0,1"""
    # talk:32202200:"I'd like you to find the owner of the dagger I gave you, and return it to them."
    # talk:32202201:"It's a very precious thing. It must have a special place in the owner's heart."
    assert t322011203_x88(text3=32202200, mode5=1)
    """State 2"""
    return 0

def t322011203_x26():
    """State 0,1"""
    # talk:32202400:"Dear Rogier likes to talk of it when abed."
    # talk:32202401:"The ancient plot, in which the first of the Demigods was slain."
    # talk:32202402:"The black knives wielded by the assassins who committed the act,"
    # talk:32202403:"along with the impressions they made, somehow hide the truth of the conspiracy."
    assert t322011203_x88(text3=32202400, mode5=1)
    """State 2"""
    return 0

def t322011203_x27():
    """State 0,1"""
    assert t322011203_x28()
    """State 2"""
    assert t322011203_x29()
    """State 3"""
    call = t322011203_x30()
    if call.Get() == 1:
        """State 5"""
        return 1
    elif call.Done():
        """State 4"""
        return 0

def t322011203_x28():
    """State 0,1"""
    SetEventFlag(11109020, FlagState.Off)
    SetEventFlag(11109021, FlagState.Off)
    SetEventFlag(11109022, FlagState.Off)
    SetEventFlag(11109023, FlagState.Off)
    SetEventFlag(11109024, FlagState.Off)
    SetEventFlag(11109025, FlagState.Off)
    SetEventFlag(11109026, FlagState.Off)
    """State 2"""
    SetEventFlagIf(not GetEventFlag(11109007), 11109020, FlagState.On)
    """State 4"""
    assert t322011203_x32()
    """State 3"""
    assert t322011203_x31()
    """State 5"""
    return 0

def t322011203_x29():
    """State 0,1"""
    if GetEventFlag(11109020):
        """State 2"""
        SetEventFlag(11109021, FlagState.Off)
        SetEventFlag(11109023, FlagState.Off)
        SetEventFlag(11109025, FlagState.Off)
    else:
        """State 4"""
        """State 5"""
        """State 3"""
        pass
    """State 9"""
    Label('L0')
    return 0
    """Unused"""
    """State 6"""
    SetEventFlag(11109020, FlagState.Off)
    SetEventFlag(11109021, FlagState.Off)
    SetEventFlag(11109025, FlagState.Off)
    Goto('L0')
    """State 7"""
    SetEventFlag(11109020, FlagState.Off)
    SetEventFlag(11109023, FlagState.Off)
    SetEventFlag(11109025, FlagState.Off)
    Goto('L0')
    """State 8"""
    SetEventFlag(11109020, FlagState.Off)
    SetEventFlag(11109021, FlagState.Off)
    SetEventFlag(11109023, FlagState.Off)
    Goto('L0')

def t322011203_x30():
    """State 0,1"""
    if (not GetEventFlag(11109020) and not GetEventFlag(11109021) and not GetEventFlag(11109022) and not GetEventFlag(11109023)
        and not GetEventFlag(11109024) and not GetEventFlag(11109025) and not GetEventFlag(11109026)):
        """State 4"""
        return 1
    else:
        """State 2"""
        # action:23220000:"Talk in secret"
        AddTalkListDataIf(GetEventFlag(11109020), 1, 23220000, -1)
        # action:23220003:"Do you know...?"
        AddTalkListDataIf(GetEventFlag(11109023), 4, 23220003, -1)
        # action:23220004:"About the Black Knifeprint"
        AddTalkListDataIf(GetEventFlag(11109026), 7, 23220004, -1)
        # action:23220006:"About Rogier"
        AddTalkListDataIf(GetEventFlag(11109025), 6, 23220006, -1)
        # action:23220001:"May I ask a favor?"
        AddTalkListDataIf(GetEventFlag(11109021), 2, 23220001, -1)
        # action:23220005:"About the Black Knifeprint"
        AddTalkListDataIf(GetEventFlag(11109024), 5, 23220005, -1)
        # action:23220002:"About the dagger"
        AddTalkListDataIf(GetEventFlag(11109022), 3, 23220002, -1)
        """State 3"""
        return 0

def t322011203_x31():
    """State 0,1"""
    if GetEventFlag(11109521):
        """State 2"""
        if GetEventFlag(11109009):
            """State 8"""
            if GetEventFlag(11109017):
                """State 4"""
                if GetEventFlag(11109527):
                    """State 6"""
                    if GetEventFlag(11109016):
                        pass
                    else:
                        """State 7"""
                        SetEventFlag(11109025, FlagState.On)
                else:
                    """State 5"""
                    SetEventFlag(11109024, FlagState.On)
            else:
                """State 9"""
                SetEventFlag(11109026, FlagState.On)
        else:
            """State 3"""
            SetEventFlag(11109023, FlagState.On)
    else:
        pass
    """State 10"""
    return 0

def t322011203_x32():
    """State 0,1"""
    if (GetEventFlag(3063) or GetEventFlag(9410)) and not GetEventFlag(4043):
        """State 2"""
        if GetEventFlag(11109008):
            """State 4"""
            if GetEventFlag(11109625):
                pass
            else:
                """State 5"""
                SetEventFlag(11109022, FlagState.On)
        else:
            """State 3"""
            SetEventFlag(11109021, FlagState.On)
    else:
        pass
    """State 6"""
    return 0

def t322011203_x33():
    """State 0,6"""
    assert GetCurrentStateElapsedTime() > 12.5
    """State 5"""
    SetEventFlag(12032714, FlagState.On)
    """State 14"""
    assert t322011203_x53()
    while True:
        """State 2"""
        ClearPreviousMenuSelection()
        """State 1"""
        ClearTalkListData()
        """State 7"""
        call = t322011203_x34()
        if call.Get() == 1:
            break
        elif call.Done():
            """State 3"""
            ShowShopMessage(TalkOptionsType.Regular)
            assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
            """State 4"""
            if GetTalkListEntryResult() == 1:
                """State 8"""
                assert t322011203_x35()
            elif GetTalkListEntryResult() == 2:
                """State 9"""
                assert t322011203_x36()
            elif GetTalkListEntryResult() == 3:
                """State 10"""
                assert t322011203_x38()
            elif GetTalkListEntryResult() == 4:
                """State 11"""
                assert t322011203_x39()
            elif GetTalkListEntryResult() == 5:
                """State 12"""
                assert t322011203_x40()
            elif GetTalkListEntryResult() == 6:
                """State 13"""
                assert t322011203_x41()
            else:
                break
    """State 15"""
    return 0

def t322011203_x34():
    """State 0,2"""
    call = t322011203_x42()
    if call.Get() == 1:
        """State 4"""
        return 1
    elif call.Done():
        """State 1"""
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 3"""
        return 0

def t322011203_x35():
    """State 0,1"""
    # talk:32204400:"I will soon lay with Godwyn."
    # talk:32204401:"And it will surely stir within me."
    # talk:32204402:"the new life of the golden prince, and first Dead of the demigods,"
    # talk:32204403:"as the rune of Those Who Live in Death."
    # talk:32204404:"Please, do one thing for me."
    # talk:32204405:"Brandish this child, my rune, and take for yourself the throne."
    # talk:32204406:"Stay the persecution of Those Who Live in Death."
    # talk:32204407:"By becoming our Elden Lord."
    assert t322011203_x87(text4=32204400, flag10=12039157, mode6=1)
    """State 2"""
    return 0

def t322011203_x36():
    """State 0,1"""
    # talk:32204500:"I will soon lay with Godwyn."
    # talk:32204501:"To conceive my child, the rune."
    # talk:32204502:"Brandish my rune, and take for yourself the throne."
    # talk:32204503:"Stay the persecution of Those Who Live in Death."
    # talk:32204504:"By becoming our Elden Lord."
    assert t322011203_x88(text3=32204500, mode5=1)
    """State 2"""
    return 0

def t322011203_x37():
    """State 0,1"""
    assert GetCurrentStateElapsedTime() > 12.5
    """State 2"""
    SetEventFlag(12032714, FlagState.On)
    """State 9"""
    assert t322011203_x53()
    """State 4"""
    ClearPreviousMenuSelection()
    while True:
        """State 3"""
        ClearTalkListData()
        """State 6"""
        # action:23220014:"Talk in secret"
        AddTalkListData(1, 23220014, -1)
        # action:20000009:"Leave"
        AddTalkListData(99, 20000009, -1)
        """State 5"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 7"""
        if GetTalkListEntryResult() == 1:
            """State 8"""
            # talk:32204600:"This is goodbye, my dear."
            # talk:32204601:"But I am satisfied."
            # talk:32204602:"I choose to lie with Godwyn of my own will. Not the remains of one chosen for me."
            # talk:32204603:"And I will bear a child."
            # talk:32204604:"Who will inherit your warmth, too."
            # talk:32204605:"What greater blessing could there be, but to be born a Deathbed Companion?"
            assert t322011203_x87(text4=32204600, flag10=12039158, mode6=1)
        else:
            """State 10"""
            return 0

def t322011203_x38():
    """State 0,1"""
    # talk:32205100:"Have you ever seen a hallowbrand?"
    # talk:32205101:"When the first of the demigods died, his flesh was marked with the half-wheel wound of the centipede."
    # talk:32205102:"Godwyn's hallowbrand has since been recovered at the Roundtable Hold."
    # talk:32205103:"But there is another hallowbrand out there somewhere."
    # talk:32205104:"And I must find it."
    # talk:32205105:"Before the time comes we receive our Lord."
    assert t322011203_x87(text4=32205100, flag10=12039159, mode6=1)
    """State 2"""
    return 0

def t322011203_x39():
    """State 0,1"""
    # talk:32205200:"When Godwyn died, a hallowbrand scored his flesh."
    # talk:32205201:"But another exists. Another mark in the shape of the half-wheel wound of the centipede."
    # talk:32205202:"And I must find it."
    # talk:32205203:"Before the time comes we receive our Lord."
    # talk:32205204:"My hands will be dirtied once more by the deed."
    # talk:32205205:"Will you still let me hold you, even then?"
    assert t322011203_x87(text4=32205200, flag10=12039160, mode6=1)
    """State 2"""
    return 0

def t322011203_x40():
    """State 0,1"""
    # talk:32205300:"When Godwyn died, a hallowbrand scored his flesh."
    # talk:32205301:"But another exists. Another mark in the shape of the half-wheel wound of the centipede."
    # talk:32205302:"And I must find it."
    # talk:32205303:"Before the time comes we receive our Lord."
    assert t322011203_x88(text3=32205300, mode5=1)
    """State 2"""
    return 0

def t322011203_x41():
    """State 0,6"""
    # talk:32205400:"This...is the other hallowbrand."
    # talk:32205401:"How did you..."
    # talk:32205402:"Oh, my utmost thanks."
    # talk:32205403:"With this, Godwyn can take his rightful place as First of the Dead."
    # talk:32205404:"And claim a second, illustrious life."
    # talk:32205405:"You are my-- our true champion."
    # talk:32205406:"And though I can't be of any use to you..."
    # talk:32205407:"Can I hold you tight, if only for a moment?"
    assert t322011203_x88(text3=32205400, mode5=1)
    """State 2"""
    SetEventFlag(12032723, FlagState.On)
    SetEventFlag(12032720, FlagState.On)
    assert GetCurrentStateElapsedTime() > 4
    """State 1"""
    # goods:8191:Cursemark of Death
    PlayerEquipmentQuantityChange(ItemType.Goods, 8191, -1)
    SetEventFlag(12039161, FlagState.On)
    """State 5"""
    # lot:103330:Radiant Baldachin's Blessing
    assert t322011203_x60(lot1=103330)
    """State 3"""
    assert GetEventFlag(12032721) and GetEventFlag(12032724)
    """State 4,7"""
    return 0

def t322011203_x42():
    """State 0,1"""
    assert t322011203_x43()
    """State 2"""
    assert t322011203_x44()
    """State 3"""
    call = t322011203_x45()
    if call.Get() == 1:
        """State 5"""
        return 1
    elif call.Done():
        """State 4"""
        return 0

def t322011203_x43():
    """State 0,1"""
    SetEventFlag(12039170, FlagState.Off)
    SetEventFlag(12039171, FlagState.Off)
    SetEventFlag(12039172, FlagState.Off)
    SetEventFlag(12039173, FlagState.Off)
    SetEventFlag(12039174, FlagState.Off)
    SetEventFlag(12039175, FlagState.Off)
    SetEventFlag(12039176, FlagState.Off)
    """State 2"""
    assert t322011203_x46()
    """State 3"""
    assert t322011203_x47()
    """State 4"""
    return 0

def t322011203_x44():
    """State 0,1"""
    return 0

def t322011203_x45():
    """State 0,2"""
    if (not GetEventFlag(12039170) and not GetEventFlag(12039171) and not GetEventFlag(12039158) and not GetEventFlag(12039173)
        and not GetEventFlag(12039174) and not GetEventFlag(12039175) and not GetEventFlag(12039176)):
        """State 4"""
        return 1
    else:
        """State 1"""
        # action:23220007:"Talk in secret"
        AddTalkListDataIf(GetEventFlag(12039170), 1, 23220007, -1)
        # action:23220012:"Give Cursemark of Death"
        AddTalkListDataIf(GetEventFlag(12039176), 6, 23220012, -1)
        # action:23220009:"Talk in secret"
        AddTalkListDataIf(GetEventFlag(12039173), 3, 23220009, -1)
        # action:23220010:"Talk in secret"
        AddTalkListDataIf(GetEventFlag(12039174), 4, 23220010, -1)
        # action:23220008:"Talk in secret"
        AddTalkListDataIf(GetEventFlag(12039171), 2, 23220008, -1)
        # action:23220011:"Talk in secret"
        AddTalkListDataIf(GetEventFlag(12039175), 5, 23220011, -1)
        """State 3"""
        return 0

def t322011203_x46():
    """State 0,4"""
    if GetEventFlag(12039161):
        """State 1"""
        if GetEventFlag(12039157):
            """State 3"""
            SetEventFlag(12039171, FlagState.On)
        else:
            """State 2"""
            SetEventFlag(12039170, FlagState.On)
    else:
        pass
    """State 5"""
    return 0

def t322011203_x47():
    """State 0,1"""
    if GetEventFlag(12039159):
        """State 2"""
        if GetEventFlag(12039160):
            """State 3"""
            # goods:8191:Cursemark of Death
            if ComparePlayerInventoryNumber(ItemType.Goods, 8191, CompareType.GreaterOrEqual, 1, False) or GetEventFlag(12039161):
                """State 4"""
                if GetEventFlag(12039161):
                    pass
                else:
                    """State 5"""
                    SetEventFlag(12039176, FlagState.On)
            else:
                """State 6"""
                SetEventFlag(12039175, FlagState.On)
        else:
            """State 7"""
            SetEventFlag(12039174, FlagState.On)
    else:
        """State 8"""
        SetEventFlag(12039173, FlagState.On)
    """State 9"""
    return 0

def t322011203_x48():
    """State 0,1"""
    assert t322011203_x12(val6=3)
    """State 2"""
    return 0

def t322011203_x49():
    """State 0,1"""
    # talk:32202700:"In truth I've heard tell from someone else,"
    # talk:32202701:"about the black knifeprints that fascinate dear Rogier so."
    assert t322011203_x87(text4=32202700, flag10=11109017, mode6=1)
    """State 3"""
    # lot:103340:Knifeprint Clue
    assert t322011203_x60(lot1=103340)
    """State 2"""
    # talk:32202750:"But It wouldn't be right to give this to him, stuck as he is in the Roundtable Hold."
    # talk:32202751:"Perhaps you could make use of it?"
    assert t322011203_x88(text3=32202750, mode5=1)
    """State 4"""
    return 0

def t322011203_x50():
    """State 0"""
    while True:
        """State 2"""
        # actionbutton:6331:"Touch Fia"
        assert (t322011203_x57(actionbutton1=6331, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                flag4=6000))
        """State 1"""
        # action:23221006:"Enter the Deathbed Dream?"
        call = t322011203_x56(action1=23221006)
        if call.Get() == 0:
            break
        elif call.Done():
            pass
        elif GetDistanceToPlayer() > 5 and not DoesSelfHaveSpEffect(9625):
            """State 3"""
            assert t322011203_x58()
    """State 4"""
    return 0

def t322011203_x51():
    """State 0,1"""
    SetEventFlag(12032725, FlagState.On)
    call = t322011203_x52()
    def ExitPause():
        SetEventFlag(12032725, FlagState.Off)
    assert not GetEventFlag(12032725)
    """State 2"""
    return 0

def t322011203_x52():
    """State 0,2"""
    assert GetEventFlag(12032726)
    """State 3"""
    assert GetCurrentStateElapsedTime() > 8.5
    """State 1"""
    SetEventFlag(12032859, FlagState.On)
    Quit()
    """Unused"""
    """State 4"""
    return 0

def t322011203_x53():
    """State 0,1"""
    # goods:3360:Baldachin's Blessing
    if ComparePlayerInventoryNumber(ItemType.Goods, 3360, CompareType.Equal, 0, False):
        """State 2"""
        # lot:103300:Baldachin's Blessing
        assert t322011203_x60(lot1=103300)
    else:
        pass
    """State 3"""
    return 0

def t322011203_x54():
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6000:"Talk"
        call = t322011203_x57(actionbutton1=6000, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                              flag4=6000)
        if call.Done():
            break
        elif GetEventFlag(11109015):
            """State 1"""
            assert not GetEventFlag(11109015)
        elif not GetEventFlag(11102843) and not RelativeAngleBetweenTwoPlayersWithAxis(-135) < 90:
            """State 2"""
            assert GetEventFlag(11102843) or RelativeAngleBetweenTwoPlayersWithAxis(-135) < 90
    """State 4"""
    return 0

def t322011203_x55():
    """State 0"""
    while True:
        """State 1"""
        # actionbutton:6332:"Talk"
        call = t322011203_x57(actionbutton1=6332, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                              flag4=6000)
        if call.Done():
            break
        elif GetEventFlag(12039156) or GetEventFlag(4129):
            """State 2"""
            # actionbutton:6330:"Be held"
            call = t322011203_x57(actionbutton1=6330, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000,
                                  flag4=6000)
            if call.Done():
                break
            elif not GetEventFlag(12039156) and not GetEventFlag(4129):
                pass
    """State 3"""
    return 0

def t322011203_x56(action1=23221006):
    """State 0,1"""
    # action:23221006:"Enter the Deathbed Dream?"
    OpenGenericDialog(DialogBoxType.CenterBottom2, action1, DialogResult.Leave, DialogBoxStyle.Unk, 2)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    if GetGenericDialogButtonResult() == DialogResult.Left:
        """State 3"""
        return 0
    else:
        """State 4"""
        return 1

def t322011203_x57(actionbutton1=_, flag5=6001, flag11=6000, flag12=6000, flag13=6000, flag14=6000, flag4=6000):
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
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t322011203_x58():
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

def t322011203_x59():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t322011203_x60(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t322011203_x61(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t322011203_x77()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t322011203_x58()
    else:
        """State 4,7"""
        call = t322011203_x92()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t322011203_x58()
    """State 9"""
    return 0

def t322011203_x62():
    """State 0,1"""
    assert t322011203_x58()
    """State 2"""
    return 0

def t322011203_x63(flag1=4123, flag2=4121, flag3=4122, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t322011203_x80(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t322011203_x79()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t322011203_x64(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t322011203_x67(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t322011203_x71(val1=val1, z1=z1)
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
            call = t322011203_x73(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t322011203_x84() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t322011203_x69(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t322011203_x65(val2=10, val3=12):
    """State 0,1"""
    call = t322011203_x75(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t322011203_x61(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t322011203_x66(flag1=4123, val2=10, val3=12):
    """State 0,8"""
    assert t322011203_x94()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t322011203_x78()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t322011203_x58()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t322011203_x67(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t322011203_x68(machine1=2000, val7=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t322011203_x57(actionbutton1=actionbutton1, flag5=flag5, flag11=6000, flag12=6000, flag13=6000,
                flag14=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t322011203_x68(machine1=_, val7=_):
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

def t322011203_x69(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t322011203_x58()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t322011203_x70()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t322011203_x85()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t322011203_x70():
    """State 0,1"""
    assert t322011203_x68(machine1=1101, val7=1101)
    """State 2"""
    return 0

def t322011203_x71(val1=5, z1=1):
    """State 0,2"""
    assert t322011203_x81()
    """State 1"""
    call = t322011203_x72()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t322011203_x83()
    """State 4"""
    return 0

def t322011203_x72():
    """State 0,1"""
    assert t322011203_x68(machine1=1000, val7=1000)
    """State 2"""
    return 0

def t322011203_x73(val5=12):
    """State 0,1"""
    call = t322011203_x74()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t322011203_x84()
    """State 3"""
    return 0

def t322011203_x74():
    """State 0,1"""
    assert t322011203_x68(machine1=1100, val7=1100)
    """State 2"""
    return 0

def t322011203_x75(val2=10, val3=12):
    """State 0,5"""
    assert t322011203_x94()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t322011203_x76()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t322011203_x86()
    """Unused"""
    """State 6"""
    return 0

def t322011203_x76():
    """State 0,2"""
    call = t322011203_x68(machine1=1102, val7=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t322011203_x77():
    """State 0,1"""
    assert t322011203_x68(machine1=1001, val7=1001)
    """State 2"""
    return 0

def t322011203_x78():
    """State 0,1"""
    assert t322011203_x68(machine1=1103, val7=1103)
    """State 2"""
    return 0

def t322011203_x79():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t322011203_x80(flag1=4123, flag2=4121, flag3=4122, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t322011203_x64(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t322011203_x66(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t322011203_x65(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t322011203_x93() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t322011203_x81():
    """State 0,1"""
    assert t322011203_x82()
    """State 2"""
    return 0

def t322011203_x82():
    """State 0,1"""
    assert t322011203_x68(machine1=1104, val7=1104)
    """State 2"""
    return 0

def t322011203_x83():
    """State 0,1"""
    call = t322011203_x68(machine1=1201, val7=1201)
    if call.Get() == 1:
        """State 2"""
        assert t322011203_x62()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t322011203_x84():
    """State 0,1"""
    call = t322011203_x68(machine1=1300, val7=1300)
    if call.Get() == 1:
        """State 2"""
        assert t322011203_x62()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t322011203_x85():
    """State 0,1"""
    call = t322011203_x68(machine1=1301, val7=1301)
    if call.Get() == 1:
        """State 2"""
        assert t322011203_x62()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t322011203_x86():
    """State 0,1"""
    call = t322011203_x68(machine1=1302, val7=1302)
    if call.Get() == 1:
        """State 2"""
        assert t322011203_x62()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t322011203_x87(text4=_, flag10=_, mode6=1):
    """State 0,5"""
    assert t322011203_x59() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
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

def t322011203_x88(text3=_, mode5=1):
    """State 0,4"""
    assert t322011203_x59() and CheckSpecificPersonTalkHasEnded(0)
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

def t322011203_x89(text2=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t322011203_x91() and CheckSpecificPersonTalkHasEnded(0)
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

def t322011203_x90(text1=32280100, mode3=1):
    """State 0,4"""
    assert t322011203_x91() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    # talk:32280100:"Will your kind never stop?"
    # talk:32280101:"Ravaging...the weak?"
    TalkToPlayer(text1, -1, -1, 1)
    """State 3"""
    if mode3 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t322011203_x91():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t322011203_x92():
    """State 0,1"""
    assert t322011203_x68(machine1=1002, val7=1002)
    """State 2"""
    return 0

def t322011203_x93():
    """State 0,1"""
    assert t322011203_x58()
    """State 2"""
    return 0

def t322011203_x94():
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

