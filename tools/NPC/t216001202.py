# -*- coding: utf-8 -*-
def t216001202_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t216001202_x34(flag1=3603, flag2=3601, flag3=3602, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    Quit()

def t216001202_1000():
    """State 0,2,3"""
    assert t216001202_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t216001202_1001():
    """State 0,2,3"""
    assert t216001202_x1()
    """State 1"""
    EndMachine(1001)
    Quit()

def t216001202_1101():
    """State 0,2,3"""
    assert t216001202_x2()
    """State 1"""
    EndMachine(1101)
    Quit()

def t216001202_1102():
    """State 0,2,3"""
    t216001202_x3()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t216001202_1103():
    """State 0,2,3"""
    assert t216001202_x4()
    """State 1"""
    EndMachine(1103)
    Quit()

def t216001202_2000():
    """State 0,2,3"""
    assert t216001202_x5(val6=10, z5=12)
    """State 1"""
    EndMachine(2000)
    Quit()

def t216001202_x0():
    """State 0,1"""
    if GetEventFlag(3605):
        """State 4"""
        def WhilePaused():
            RequestAnimation(20030, -1)
        assert t216001202_x6()
    elif GetEventFlag(3607):
        """State 5"""
        def WhilePaused():
            RequestAnimation(20030, -1)
        assert t216001202_x7()
    elif GetEventFlag(3610):
        """State 6"""
        def WhilePaused():
            RequestAnimation(20030, -1)
        assert t216001202_x12()
    elif GetEventFlag(3611) or GetEventFlag(3612):
        """State 7"""
        def WhilePaused():
            RequestAnimation(20030, -1)
        assert t216001202_x14()
    elif GetEventFlag(3613):
        """State 8"""
        def WhilePaused():
            RequestAnimation(20030, -1)
        assert t216001202_x20()
    elif GetEventFlag(3615):
        """State 9"""
        def WhilePaused():
            RequestAnimation(20030, -1)
        assert t216001202_x23()
    else:
        """State 2"""
        pass
    """State 3"""
    SetEventFlag(1045379208, FlagState.On)
    """State 10"""
    return 0

def t216001202_x1():
    """State 0,1"""
    if GetEventFlag(3617):
        """State 3"""
        pass
    elif GetEventFlag(3615):
        """State 2,4"""
        # talk:21680900:"I am no bringer of bale."
        # talk:21680901:"I must return to Ranni's side."
        assert t216001202_x61(text1=21680900, mode3=1)
    else:
        """State 5"""
        # talk:21680400:"Hmph. Pathetic little man."
        # talk:21680500:"Don't show your face again."
        # talk:21680501:"Stay away from mistress Ranni."
        assert t216001202_x25(text3=21680400, text4=21680500)
    """State 6"""
    return 0

def t216001202_x2():
    """State 0,1"""
    if GetEventFlag(3605):
        """State 2"""
        # talk:21680000:"Oh?"
        # talk:21680100:"What are you playing at?"
        assert t216001202_x27(flag9=1045372700, flag10=1045372701, text5=21680000, text6=21680100)
    elif GetEventFlag(3607):
        """State 3"""
        # talk:21680000:"Oh?"
        # talk:21680100:"What are you playing at?"
        assert t216001202_x27(flag9=1044342700, flag10=1044342701, text5=21680000, text6=21680100)
    elif GetEventFlag(3610):
        """State 4"""
        # talk:21680000:"Oh?"
        # talk:21680100:"What are you playing at?"
        assert t216001202_x27(flag9=12022730, flag10=12022731, text5=21680000, text6=21680100)
    elif GetEventFlag(3611):
        """State 5"""
        # talk:21680000:"Oh?"
        # talk:21680100:"What are you playing at?"
        assert t216001202_x27(flag9=1051362730, flag10=1051362731, text5=21680000, text6=21680100)
    elif GetEventFlag(3613):
        """State 7"""
        # talk:21680000:"Oh?"
        # talk:21680100:"What are you playing at?"
        assert t216001202_x27(flag9=1052382720, flag10=1052382721, text5=21680000, text6=21680100)
    elif GetEventFlag(3615):
        """State 6"""
        # talk:21680800:"Stop, please..."
        # talk:21680810:"You think me a bringer of bale as well?"
        assert t216001202_x27(flag9=1044352710, flag10=1044352711, text5=21680800, text6=21680810)
    """State 8"""
    return 0

def t216001202_x3():
    """State 0,1"""
    if GetEventFlag(3605):
        """State 3"""
        # talk:21680200:"Fine."
        # talk:21680201:"Time to douse your little flame."
        # talk:21680300:"Alright then."
        # talk:21680301:"Better to put you down now."
        # talk:21680302:"Before you trouble mistress Ranni."
        # talk:21681100:"Didn't I say? No harm can befall a shadow."
        # talk:21681200:"I...am shadowbound."
        # talk:21681201:"Wherever mistress Ranni goes, I follow."
        # talk:21681202:"You are a danger. You die here."
        assert (t216001202_x9(flag11=1045379202, text7=21680200, text8=21680300, text9=21681100, text10=21681200,
                text11=21681200, text12=21681200))
    elif GetEventFlag(3607):
        """State 5"""
        # talk:21680200:"Fine."
        # talk:21680201:"Time to douse your little flame."
        # talk:21680300:"Alright then."
        # talk:21680301:"Better to put you down now."
        # talk:21680302:"Before you trouble mistress Ranni."
        # talk:21681100:"Didn't I say? No harm can befall a shadow."
        # talk:21681200:"I...am shadowbound."
        # talk:21681201:"Wherever mistress Ranni goes, I follow."
        # talk:21681202:"You are a danger. You die here."
        assert (t216001202_x9(flag11=1044349252, text7=21680200, text8=21680300, text9=21681100, text10=21681200,
                text11=21681200, text12=21681200))
    elif GetEventFlag(3610):
        """State 6"""
        # talk:21680200:"Fine."
        # talk:21680201:"Time to douse your little flame."
        # talk:21680300:"Alright then."
        # talk:21680301:"Better to put you down now."
        # talk:21680302:"Before you trouble mistress Ranni."
        # talk:21681100:"Didn't I say? No harm can befall a shadow."
        # talk:21681200:"I...am shadowbound."
        # talk:21681201:"Wherever mistress Ranni goes, I follow."
        # talk:21681202:"You are a danger. You die here."
        assert (t216001202_x9(flag11=12029152, text7=21680200, text8=21680300, text9=21681100, text10=21681200,
                text11=21681200, text12=21681200))
    elif GetEventFlag(3611):
        """State 7"""
        # talk:21680200:"Fine."
        # talk:21680201:"Time to douse your little flame."
        # talk:21680300:"Alright then."
        # talk:21680301:"Better to put you down now."
        # talk:21680302:"Before you trouble mistress Ranni."
        # talk:21681100:"Didn't I say? No harm can befall a shadow."
        # talk:21681200:"I...am shadowbound."
        # talk:21681201:"Wherever mistress Ranni goes, I follow."
        # talk:21681202:"You are a danger. You die here."
        assert (t216001202_x9(flag11=1051369352, text7=21680200, text8=21680300, text9=21681100, text10=21681200,
                text11=21681200, text12=21681200))
    elif GetEventFlag(3613):
        """State 9"""
        # talk:21680200:"Fine."
        # talk:21680201:"Time to douse your little flame."
        # talk:21680300:"Alright then."
        # talk:21680301:"Better to put you down now."
        # talk:21680302:"Before you trouble mistress Ranni."
        # talk:21681100:"Didn't I say? No harm can befall a shadow."
        # talk:21681200:"I...am shadowbound."
        # talk:21681201:"Wherever mistress Ranni goes, I follow."
        # talk:21681202:"You are a danger. You die here."
        assert (t216001202_x9(flag11=1052389302, text7=21680200, text8=21680300, text9=21681100, text10=21681200,
                text11=21681200, text12=21681200))
    elif GetEventFlag(3615):
        """State 8"""
        # talk:21680820:"Fine. I am Ranni's shadow and it's for her that I fight."
        # talk:21680821:"Whatever any of you might call me."
        # talk:21681100:"Didn't I say? No harm can befall a shadow."
        # talk:21681200:"I...am shadowbound."
        # talk:21681201:"Wherever mistress Ranni goes, I follow."
        # talk:21681202:"You are a danger. You die here."
        assert (t216001202_x9(flag11=1044359252, text7=21680820, text8=21680820, text9=21681100, text10=21681200,
                text11=21681200, text12=21681200))
    elif GetEventFlag(3617):
        """State 4"""
        assert t216001202_x10()
    """State 2"""
    Quit()
    """Unused"""
    """State 10"""
    return 0

def t216001202_x4():
    """State 0,1"""
    if GetEventFlag(3617):
        """State 3"""
        pass
    elif GetEventFlag(3615):
        """State 2,4"""
        # talk:21681000:"Tell...me..."
        # talk:21681001:"Why... Why am I...bale to Ranni?"
        assert t216001202_x61(text1=21681000, mode3=1)
    else:
        """State 5"""
        # talk:21680600:"You're...you're strong of arm."
        # talk:21680601:"But ask yourself..."
        # talk:21680602:"What harm can be done...to a shadow?"
        # talk:21680700:"Traitorous wretch..."
        # talk:21680701:"You're...you're a danger..."
        assert t216001202_x26(text1=21680600, text2=21680700)
    """State 6"""
    return 0

def t216001202_x5(val6=10, z5=12):
    """State 0"""
    while True:
        """State 3"""
        if GetEventFlag(3605):
            """State 2,6"""
            call = t216001202_x8(val6=val6, z5=z5)
            if call.Done():
                break
            elif not GetEventFlag(3605):
                pass
        elif GetEventFlag(3611) or GetEventFlag(3612):
            """State 7"""
            # actionbutton:6000:"Talk"
            call = t216001202_x28(actionbutton1=6000, flag5=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000,
                                  flag4=6000)
            if call.Done():
                """State 4"""
                SetEventFlag(1051369358, FlagState.On)
                break
            elif not GetEventFlag(3611) and not GetEventFlag(3612):
                pass
        elif GetEventFlag(3617):
            """State 8"""
            call = t216001202_x10()
            if call.Done():
                break
            elif not GetEventFlag(3617):
                pass
        elif GetEventFlag(3607) or GetEventFlag(3610) or GetEventFlag(3613) or GetEventFlag(3615):
            """State 1,5"""
            # actionbutton:6000:"Talk"
            call = t216001202_x28(actionbutton1=6000, flag5=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000,
                                  flag4=6000)
            if call.Done():
                break
            elif not GetEventFlag(3607) and not GetEventFlag(3610) and not GetEventFlag(3613) and not GetEventFlag(3615):
                pass
    """State 9"""
    return 0

def t216001202_x6():
    """State 0,1"""
    if not GetEventFlag(1045379205):
        """State 2,4"""
        # talk:21600200:"Who goes there?"
        # talk:21600201:"Kalé send you, did he? Ever the bloody busybody."
        # talk:21600202:"Hmm. Maybe to him, you don't seem so strange."
        # talk:21600203:"The name's Blaidd. I'm looking for a man who goes by "Darriwil"."
        # talk:21600204:"He fled somewhere nearby. Or so I've heard."
        # talk:21600205:"Come tell me if you find him before I do."
        # talk:21600206:"I can offer you ample reward."
        assert t216001202_x58(text14=21600200, flag12=1045379205, mode6=1)
    else:
        """State 3,5"""
        # talk:21600300:"Darriwil is nothing but a traitor."
        # talk:21600301:"And in need of a fitting end to his tale."
        assert t216001202_x59(text13=21600300, mode5=1)
    """State 6"""
    return 0

def t216001202_x7():
    """State 0,1"""
    if not GetEventFlag(1044349255):
        """State 2,5"""
        # talk:21602000:"...Right. There you are."
        # talk:21602001:"Had to work for it, but it's done."
        # talk:21602002:"Don't say I'm not a man of my word. Here's your prize."
        assert t216001202_x58(text14=21602000, flag12=1044349255, mode6=1)
        """State 6"""
        # lot:101500:Somber Smithing Stone [2]
        assert t216001202_x31(lot1=101500)
    elif not GetEventFlag(1044349256):
        """State 3,7"""
        # talk:21602100:"Oh yes, I should say,"
        # talk:21602101:"If you venture north to Raya Lucaria, and come across a venerable blacksmith who's a little on the large side..."
        # talk:21602102:"Tell him I sent you."
        # talk:21602103:"And he'll be sure to treat you right."
        # talk:21602104:"I owe you one, I reckon."
        assert t216001202_x58(text14=21602100, flag12=1044349256, mode6=1)
    else:
        """State 4,8"""
        # talk:21602200:"That's enough chit-chat for now."
        # talk:21602201:"It's time we parted ways."
        assert t216001202_x59(text13=21602200, mode5=1)
    """State 9"""
    return 0

def t216001202_x8(val6=10, z5=12):
    """State 0,5"""
    if GetEventFlag(1045370711):
        """State 6"""
        Label('L0')
        # actionbutton:6000:"Talk"
        assert (t216001202_x28(actionbutton1=6000, flag5=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000,
                flag4=6000))
    else:
        """State 7"""
        call = t216001202_x11()
        assert GetEventFlag(1045370711)
        """State 8"""
        assert t216001202_x29()
        """State 1"""
        assert GetEventFlag(1045372707)
        """State 2"""
        if GetDistanceToPlayer() < val6:
            """State 4"""
            pass
        else:
            """State 3"""
            Goto('L0')
    """State 9"""
    return 0

def t216001202_x9(flag11=_, text7=_, text8=_, text9=21681100, text10=21681200, text11=21681200, text12=21681200):
    """State 0,2"""
    if not GetEventFlag(flag11):
        """State 4"""
        if GetEventFlag(1045379207):
            """State 6"""
            assert t216001202_x24(flag11=flag11, text7=text9, text8=text10)
        elif GetEventFlag(1045379209):
            """State 7"""
            assert t216001202_x24(flag11=flag11, text7=text11, text8=text12)
        else:
            """State 5"""
            assert t216001202_x24(flag11=flag11, text7=text7, text8=text8)
    else:
        """State 3"""
        pass
    """State 1"""
    Quit()
    """Unused"""
    """State 8"""
    return 0

def t216001202_x10():
    """State 0"""
    while True:
        """State 2"""
        if not GetEventFlag(1034509225) and GetDistanceToPlayer() < 50 and not GetEventFlag(1034502700):
            """State 1,3"""
            # talk:21612000:"..."
            # talk:21612001:"No. I'm part of her very being!"
            # talk:21612002:"I could never betray her!"
            # talk:21612003:"No matter what might happen..."
            # talk:21612004:"Ranni... She needs me..."
            call = t216001202_x60(text5=21612000, flag9=1034509225, mode4=1)
            def WhilePaused():
                GiveSpEffectToSelfIf(not CheckSpecificPersonTalkHasEnded(0), 9625)
            if (call.Done() and CheckSpecificPersonTalkHasEnded(0)) or GetEventFlag(1034502700):
                pass
            elif GetDistanceToPlayer() > 60:
                """State 5"""
                assert t216001202_x29()
        elif not GetEventFlag(1034509226) and GetEventFlag(1034502700) and GetDistanceToPlayer() < 70:
            """State 4"""
            # talk:21612100:"<growling>"
            call = t216001202_x60(text5=21612100, flag9=1034509226, mode4=1)
            def WhilePaused():
                GiveSpEffectToSelfIf(not CheckSpecificPersonTalkHasEnded(0), 9625)
            if call.Done() and CheckSpecificPersonTalkHasEnded(0):
                pass
            elif GetDistanceToPlayer() > 80:
                """State 6"""
                assert t216001202_x29()
    """Unused"""
    """State 7"""
    return 0

def t216001202_x11():
    """State 0"""
    while True:
        """State 2"""
        if GetEventFlag(1045379220):
            """State 1,5"""
            SetEventFlag(1045379220, FlagState.Off)
            SetEventFlag(1045379206, FlagState.On)
            """State 10"""
            # talk:21600100:"<howl>"
            assert t216001202_x61(text1=21600100, mode3=1)
            """State 3"""
            def WhilePaused():
                GiveSpEffectToSelfIf(not CheckSpecificPersonTalkHasEnded(0), 9625)
            def ExitPause():
                SetEventFlag(1045372705, FlagState.On)
            if GetDistanceToPlayer() > 155:
                pass
            elif CheckSpecificPersonTalkHasEnded(0):
                continue
            elif GetEventFlag(1045379222):
                """State 4"""
                Label('L0')
                """State 6"""
                SetEventFlag(1045379222, FlagState.Off)
                """State 8"""
                SetEventFlag(1045372705, FlagState.On)
                SetEventFlag(1045379206, FlagState.On)
                """State 11"""
                # talk:21600100:"<howl>"
                assert t216001202_x61(text1=21600100, mode3=1)
                """State 7"""
                def WhilePaused():
                    GiveSpEffectToSelfIf(not CheckSpecificPersonTalkHasEnded(0), 9625)
                def ExitPause():
                    SetEventFlag(1045372706, FlagState.On)
                if GetDistanceToPlayer() > 45:
                    pass
                elif CheckSpecificPersonTalkHasEnded(0):
                    continue
        elif GetEventFlag(1045379222):
            Goto('L0')
        """State 9"""
        call = t216001202_x29()
        assert call.Done() or call.Done()
    """Unused"""
    """State 12"""
    return 0

def t216001202_x12():
    """State 0,1"""
    if GetEventFlag(12029155):
        """State 2"""
        if GetEventFlag(12029156):
            """State 3"""
            if not GetEventFlag(1034509330) and not GetEventFlag(1034499224):
                """State 7"""
                # talk:21604300:"Leave this place to me. You just do what you feel is right."
                # talk:21604301:"If either of us learns anything, we tell the other. Right?"
                # talk:21604302:"And if we reach a dead end, I suppose we go back to the source."
                # talk:21604303:"Seluvis rarely gives a straight answer, the first time."
                assert t216001202_x59(text13=21604300, mode5=1)
            else:
                """State 4"""
                if GetEventFlag(12029157):
                    """State 9"""
                    # talk:21605100:"You're coming too, right? To Radahn's festivities..."
                    # talk:21605101:"I'll meet you at Redmane Castle in Caelid."
                    # talk:21605102:"The way ahead is pleasingly simple. We fight, sword and fang."
                    assert t216001202_x59(text13=21605100, mode5=1)
                else:
                    """State 8"""
                    assert t216001202_x13()
        else:
            """State 6"""
            # talk:21604100:"I jest, I wouldn't go that far."
            # talk:21604101:"Besides, I should check on some things here."
            # talk:21604102:"Leave this place to me. You just do what you feel is right."
            # talk:21604103:"If either of us learns anything, we tell the other. Right?"
            assert t216001202_x58(text14=21604100, flag12=12029156, mode6=1)
    else:
        """State 5"""
        # talk:21604000:"Ah, good to see you."
        # talk:21604001:"Apologies mate, but I don't have much to report."
        # talk:21604002:"I can see bloody Nokron, right above me, but I'm absolutely stumped."
        # talk:21604003:"I've tried all the gateways, to no avail..."
        # talk:21604004:"...Perhaps it's time to ask Seluvis?"
        # talk:21604005:"I recall that spiteful little rat acting like he knew something..."
        # talk:21604006:"Let's give him a squeeze. Show him just how sharp my teeth are..."
        assert t216001202_x58(text14=21604000, flag12=12029155, mode6=1)
    """State 10"""
    return 0

def t216001202_x13():
    """State 0,8"""
    # talk:21604200:"Ah. Well met."
    # talk:21604201:"What news?"
    assert t216001202_x59(text13=21604200, mode5=1)
    """State 2"""
    ClearPreviousMenuSelection()
    """State 3"""
    ClearTalkListData()
    """State 4"""
    if GetEventFlag(1034499224) or GetEventFlag(1044369223):
        """State 1"""
        # action:22161001:"Tell Sellen's story"
        AddTalkListDataIf(GetEventFlag(1044369223), 2, 22161001, -1)
        # action:22161003:"Tell Iji's story"
        AddTalkListDataIf(GetEventFlag(1034499224), 3, 22161003, -1)
        # action:22161002:"Don't say anything"
        AddTalkListData(4, 22161002, -1)
    else:
        """State 5"""
        # action:22161000:"I still don't understand"
        AddTalkListData(1, 22161000, -1)
    """State 6"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 7"""
    if GetTalkListEntryResult() == 1:
        """State 9"""
        Label('L0')
        # talk:21605200:"Right. I see."
        # talk:21605201:"Leave this place to me. You just do what you feel is right."
        # talk:21605202:"If either of us learns anything, we tell the other. Right?"
        assert t216001202_x59(text13=21605200, mode5=1)
    elif GetTalkListEntryResult() == 2:
        """State 11"""
        # talk:21605000:"Hmm..."
        # talk:21605001:"So Ranni's fate is kept in stasis by Starscourge Radahn..."
        # talk:21605002:"That reminds me of something I heard."
        # talk:21605003:"There's a festival being held at the castle on the southern edge of the Caelid Wilds, east of Limgrave."
        # talk:21605004:"It's a festival of combat. And I heard...that you can fight Radahn himself.\nHe who was once called the strongest of all the demigods..."
        # talk:21605005:"Maybe it's just a coincidence, but I think it's worth investigating."
        # talk:21605006:"I'll be on my way to this festival of Radahn then..."
        assert t216001202_x58(text14=21605000, flag12=12029157, mode6=1)
    elif GetTalkListEntryResult() == 3:
        """State 10"""
        # talk:21605300:"Hmm..."
        # talk:21605301:"So Ranni's fate is kept in stasis by Starscourge Radahn..."
        # talk:21605302:"And there's a festival of war being held at Redmane Castle in Caelid,"
        # talk:21605303:"where you can fight the man himself, once the strongest of the demigods."
        # talk:21605304:"It's all coming together. Seems like Iji was on to something."
        # talk:21605305:"I'll be on my way to this festival of Radahn then..."
        assert t216001202_x58(text14=21605300, flag12=12029157, mode6=1)
    elif GetTalkListEntryResult() == 4:
        Goto('L0')
    else:
        pass
    """State 12"""
    return 0

def t216001202_x14():
    """State 0,1"""
    if GetEventFlag(1034509410):
        """State 2"""
        assert t216001202_x15()
    else:
        """State 3"""
        assert t216001202_x16()
    """State 4"""
    return 0

def t216001202_x15():
    """State 0,1"""
    if GetEventFlag(1051369355):
        """State 3"""
        assert t216001202_x18()
    else:
        """State 2"""
        assert t216001202_x17()
    """State 4"""
    return 0

def t216001202_x16():
    """State 0,1"""
    if GetEventFlag(1051369355):
        """State 3"""
        # talk:21606600:"Hm. Nothing to do but wait. Until the festival begins."
        assert t216001202_x59(text13=21606600, mode5=1)
    else:
        """State 2"""
        assert t216001202_x19()
    """State 4"""
    return 0

def t216001202_x17():
    """State 0,1"""
    if GetEventFlag(12029157):
        """State 2"""
        # talk:21606000:"Ah, there you are. Took your sweet time."
        # talk:21606001:"The players are all made up, and waiting for the curtain..."
        # talk:21606002:"Let's give them a show to remember, eh."
        # talk:21606003:"Just don't you go dying on me. For Ranni's sake, too."
        assert t216001202_x58(text14=21606000, flag12=1051369355, mode6=1)
    else:
        """State 3"""
        # talk:21606300:"Ah, thought I might find you here."
        # talk:21606301:"I must admit I was a little worried. We missed our meeting."
        # talk:21606302:"But it looks like you're still in one piece, eh."
        # talk:21606303:"You must have heard by now, right?"
        # talk:21606304:"That Starscourge Radahn holds Ranni's fate in stasis."
        # talk:21606305:"But once he's out of the way, it will spring back into motion."
        # talk:21606306:"So now, we stand against the demigod once known as the strongest of them all."
        # talk:21606307:"The way ahead is pleasingly simple. We fight, sword and fang."
        assert t216001202_x58(text14=21606300, flag12=1051369355, mode6=1)
    """State 4"""
    return 0

def t216001202_x18():
    """State 0,1"""
    if GetEventFlag(1044349258):
        """State 2"""
        # talk:21606100:"Once more into the fray together, eh."
        # talk:21606101:"Heh. This might even be fun."
        assert t216001202_x59(text13=21606100, mode5=1)
    else:
        """State 3"""
        # talk:21606200:"Into the fray together, eh."
        # talk:21606201:"Heh. Let's see what you're made of."
        assert t216001202_x59(text13=21606200, mode5=1)
    """State 4"""
    return 0

def t216001202_x19():
    """State 0,1"""
    if GetEventFlag(1045379208):
        """State 3"""
        # talk:21606400:"Hm. Long time."
        # talk:21606401:"Seems we're fated to keep crossing paths."
        # talk:21606402:"Now, we find ourselves at a festival of combat, pitted against Radahn, once the strongest of the demigods."
        # talk:21606403:"The way ahead is pleasingly simple. A path forged by sword and fang."
        assert t216001202_x58(text14=21606400, flag12=1051369355, mode6=1)
    else:
        """State 4"""
        # talk:21606500:"Mm... As a fellow combatant, allow me to introduce myself."
        # talk:21606501:"Blaidd, warrior."
        # talk:21606502:"Now, we find ourselves pitted against Radahn, once the strongest of the demigods."
        # talk:21606503:"The way ahead is pleasingly simple; a path forged by sword and fang."
        assert t216001202_x58(text14=21606500, flag12=1051369355, mode6=1)
        """State 2"""
        SetEventFlag(1045379208, FlagState.On)
    """State 5"""
    return 0

def t216001202_x20():
    """State 0,1"""
    if GetEventFlag(1034509412):
        """State 2"""
        assert t216001202_x21()
    else:
        """State 3"""
        assert t216001202_x22()
    """State 4"""
    return 0

def t216001202_x21():
    """State 0,1"""
    if GetEventFlag(1052389305):
        """State 4"""
        # talk:21608100:"Let's meet where the falling star bit the earth."
        # talk:21608101:"And we'll go into battle again, side by side."
        # talk:21608102:"My only purpose is to fight for Ranni's fate, sword and fang."
        # talk:21608103:"The curtain's rising...on the final act."
        assert t216001202_x59(text13=21608100, mode5=1)
    else:
        """State 3"""
        # talk:21608000:"Ah, good. I was waiting for you."
        # talk:21608001:"What a sick way to fight, eh."
        # talk:21608002:"The glory of the clash is shared, by Radahn and you."
        # talk:21608003:"And hah! Did you see that, afterwards?"
        # talk:21608004:"A falling star, right before our eyes!"
        # talk:21608005:"I can't fathom how Radahn was holding back something of that scale."
        # talk:21608006:"He was a living legend, if ever I saw one."
        # talk:21608007:"And, the path has now been cleared."
        # talk:21608008:"To Nokron, where Ranni's fate will be decided."
        # talk:21608009:"Let's meet where the falling star bit the earth."
        # talk:21608010:"We'll take up our swords once more. For mistress Ranni."
        assert t216001202_x58(text14=21608000, flag12=1052389305, mode6=1)
        """State 2"""
        SetEventFlag(1052389306, FlagState.On)
    """State 5"""
    return 0

def t216001202_x22():
    """State 0,1"""
    if GetEventFlag(1052389305):
        """State 2"""
        if GetEventFlag(1052389307):
            """State 6"""
            # talk:21608400:"If it's on the cards, I'd be glad to meet again."
            # talk:21608401:"You are a fine warrior."
            assert t216001202_x59(text13=21608400, mode5=1)
        else:
            """State 5"""
            # talk:21608300:"Well, it's time I left."
            # talk:21608301:"The wheel of fate has been set into motion."
            # talk:21608302:"If it's on the cards, I'd be glad to meet again."
            # talk:21608303:"You are a fine warrior."
            assert t216001202_x58(text14=21608300, flag12=1052389307, mode6=1)
            """State 3"""
            SetEventFlag(1052389306, FlagState.On)
    else:
        """State 4"""
        # talk:21608200:"Hmph, what a sick way to fight, eh mate."
        # talk:21608201:"The glory of the clash is shared, by Radahn and you."
        # talk:21608202:"And then a falling star, right before our eyes!"
        # talk:21608203:"I can't fathom how Radahn was holding back something of that scale."
        # talk:21608204:"He was a living legend, if ever I saw one."
        assert t216001202_x58(text14=21608200, flag12=1052389305, mode6=1)
    """State 7"""
    return 0

def t216001202_x23():
    """State 0,1"""
    if GetEventFlag(1044359256):
        """State 3"""
        # talk:21611100:"I'm going to see mistress Ranni, now."
        # talk:21611101:"I don't know what came over old Iji,"
        # talk:21611102:"but even if the odds are slim, I need to check the mistress is safe."
        assert t216001202_x59(text13=21611100, mode5=1)
    else:
        """State 2"""
        # talk:21611000:"My thanks, friend."
        # talk:21611001:"I'm going to see mistress Ranni, now."
        # talk:21611002:"I don't know what came over old Iji,"
        # talk:21611003:"but even if the odds are slim, I need to check the mistress is safe."
        # talk:21611004:"Now, Ranni can finally set in motion"
        # talk:21611005:"the fight against her fate she's dreamt of for so long."
        assert t216001202_x58(text14=21611000, flag12=1044359256, mode6=1)
    """State 4"""
    return 0

def t216001202_x24(flag11=_, text7=_, text8=_):
    """State 0,1"""
    if GetEventFlag(1034509410):
        """State 3"""
        t216001202_x60(text5=text8, flag9=flag11, mode4=1)
        Quit()
    else:
        """State 2"""
        t216001202_x60(text5=text7, flag9=flag11, mode4=1)
        Quit()
    """Unused"""
    """State 4"""
    return 0

def t216001202_x25(text3=21680400, text4=21680500):
    """State 0,1"""
    if GetEventFlag(1034509410):
        """State 2"""
        assert t216001202_x61(text1=text4, mode3=1)
    else:
        """State 3"""
        assert t216001202_x61(text1=text3, mode3=1)
    """State 4"""
    return 0

def t216001202_x26(text1=21680600, text2=21680700):
    """State 0,1"""
    if GetEventFlag(1034509410):
        """State 3"""
        assert t216001202_x61(text1=text2, mode3=1)
    else:
        """State 2"""
        assert t216001202_x61(text1=text1, mode3=1)
    """State 4"""
    return 0

def t216001202_x27(flag9=_, flag10=_, text5=_, text6=_):
    """State 0,1"""
    if not GetEventFlag(flag9):
        """State 3"""
        assert t216001202_x60(text5=text5, flag9=flag9, mode4=1)
    elif not GetEventFlag(flag10):
        """State 4"""
        assert t216001202_x60(text5=text6, flag9=flag10, mode4=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t216001202_x28(actionbutton1=6000, flag5=6001, flag13=6000, flag14=6000, flag15=6000, flag16=6000, flag4=6000):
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

def t216001202_x29():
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

def t216001202_x30():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t216001202_x31(lot1=101500):
    """State 0,1"""
    # lot:101500:Somber Smithing Stone [2]
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t216001202_x32(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t216001202_x48()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t216001202_x29()
    else:
        """State 4,7"""
        call = t216001202_x63()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t216001202_x29()
    """State 9"""
    return 0

def t216001202_x33():
    """State 0,1"""
    assert t216001202_x29()
    """State 2"""
    return 0

def t216001202_x34(flag1=3603, flag2=3601, flag3=3602, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t216001202_x51(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t216001202_x50()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t216001202_x35(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t216001202_x38(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t216001202_x42(val1=val1, z1=z1)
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
            call = t216001202_x44(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t216001202_x55() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t216001202_x40(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t216001202_x36(val2=10, val3=12):
    """State 0,1"""
    call = t216001202_x46(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t216001202_x32(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t216001202_x37(flag1=3603, val2=10, val3=12):
    """State 0,8"""
    assert t216001202_x65()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t216001202_x49()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t216001202_x29()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t216001202_x38(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t216001202_x39(machine1=2000, val7=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t216001202_x28(actionbutton1=actionbutton1, flag5=flag5, flag13=6000, flag14=6000, flag15=6000,
                flag16=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t216001202_x39(machine1=_, val7=_):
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

def t216001202_x40(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t216001202_x29()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t216001202_x41()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t216001202_x56()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t216001202_x41():
    """State 0,1"""
    assert t216001202_x39(machine1=1101, val7=1101)
    """State 2"""
    return 0

def t216001202_x42(val1=5, z1=1):
    """State 0,2"""
    assert t216001202_x52()
    """State 1"""
    call = t216001202_x43()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t216001202_x54()
    """State 4"""
    return 0

def t216001202_x43():
    """State 0,1"""
    assert t216001202_x39(machine1=1000, val7=1000)
    """State 2"""
    return 0

def t216001202_x44(val5=12):
    """State 0,1"""
    call = t216001202_x45()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t216001202_x55()
    """State 3"""
    return 0

def t216001202_x45():
    """State 0,1"""
    assert t216001202_x39(machine1=1100, val7=1100)
    """State 2"""
    return 0

def t216001202_x46(val2=10, val3=12):
    """State 0,5"""
    assert t216001202_x65()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t216001202_x47()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t216001202_x57()
    """Unused"""
    """State 6"""
    return 0

def t216001202_x47():
    """State 0,2"""
    call = t216001202_x39(machine1=1102, val7=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t216001202_x48():
    """State 0,1"""
    assert t216001202_x39(machine1=1001, val7=1001)
    """State 2"""
    return 0

def t216001202_x49():
    """State 0,1"""
    assert t216001202_x39(machine1=1103, val7=1103)
    """State 2"""
    return 0

def t216001202_x50():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t216001202_x51(flag1=3603, flag2=3601, flag3=3602, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t216001202_x35(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t216001202_x37(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t216001202_x36(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or IsPlayerDead():
            pass
        """State 4"""
        assert t216001202_x64() and not GetEventFlag(9000)
    """Unused"""
    """State 5"""
    return 0

def t216001202_x52():
    """State 0,1"""
    assert t216001202_x53()
    """State 2"""
    return 0

def t216001202_x53():
    """State 0,1"""
    assert t216001202_x39(machine1=1104, val7=1104)
    """State 2"""
    return 0

def t216001202_x54():
    """State 0,1"""
    call = t216001202_x39(machine1=1201, val7=1201)
    if call.Get() == 1:
        """State 2"""
        assert t216001202_x33()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t216001202_x55():
    """State 0,1"""
    call = t216001202_x39(machine1=1300, val7=1300)
    if call.Get() == 1:
        """State 2"""
        assert t216001202_x33()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t216001202_x56():
    """State 0,1"""
    call = t216001202_x39(machine1=1301, val7=1301)
    if call.Get() == 1:
        """State 2"""
        assert t216001202_x33()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t216001202_x57():
    """State 0,1"""
    call = t216001202_x39(machine1=1302, val7=1302)
    if call.Get() == 1:
        """State 2"""
        assert t216001202_x33()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t216001202_x58(text14=_, flag12=_, mode6=1):
    """State 0,5"""
    assert t216001202_x30() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text14, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 4"""
    if mode6 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 2"""
    SetEventFlag(flag12, FlagState.On)
    """State 6"""
    return 0

def t216001202_x59(text13=_, mode5=1):
    """State 0,4"""
    assert t216001202_x30() and CheckSpecificPersonTalkHasEnded(0)
    """State 1"""
    TalkToPlayer(text13, -1, -1, 0)
    assert CheckSpecificPersonTalkHasEnded(0)
    """State 3"""
    if mode5 == 0:
        pass
    else:
        """State 2"""
        ReportConversationEndToHavokBehavior()
    """State 5"""
    return 0

def t216001202_x60(text5=_, flag9=_, mode4=1):
    """State 0,5"""
    assert t216001202_x62() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 1"""
    TalkToPlayer(text5, -1, -1, 1)
    """State 4"""
    if mode4 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t216001202_x61(text1=_, mode3=1):
    """State 0,4"""
    assert t216001202_x62() and CheckSpecificPersonTalkHasEnded(0)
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

def t216001202_x62():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t216001202_x63():
    """State 0,1"""
    assert t216001202_x39(machine1=1002, val7=1002)
    """State 2"""
    return 0

def t216001202_x64():
    """State 0,1"""
    assert t216001202_x29()
    """State 2"""
    return 0

def t216001202_x65():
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

