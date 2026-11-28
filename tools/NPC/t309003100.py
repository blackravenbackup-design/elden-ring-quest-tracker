# -*- coding: utf-8 -*-
def t309003100_1():
    """State 0"""
    if GetEventFlag(3685) or GetEventFlag(3691):
        """State 1"""
        Label('L0')
        # actionbutton:6000:"Talk"
        call = t309003100_x62(flag1=3683, flag2=3681, flag3=3682, val1=5, val2=50, val3=50, val4=10, val5=12, actionbutton1=6000,
                              flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000,
                              z4=1000000, mode1=1, mode2=1)
        assert not GetEventFlag(3685) and not GetEventFlag(3691)
    else:
        pass
    """State 2"""
    # actionbutton:6000:"Talk"
    call = t309003100_x62(flag1=3683, flag2=3681, flag3=3682, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                          flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000,
                          z4=1000000, mode1=1, mode2=1)
    assert GetEventFlag(3685) or GetEventFlag(3691)
    Goto('L0')

def t309003100_1000():
    """State 0,2,3"""
    assert t309003100_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t309003100_1001():
    """State 0,2,3"""
    assert t309003100_x1()
    """State 1"""
    EndMachine(1001)
    Quit()

def t309003100_1101():
    """State 0,2,3"""
    assert t309003100_x2()
    """State 1"""
    EndMachine(1101)
    Quit()

def t309003100_1102():
    """State 0,2,3"""
    t309003100_x3()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t309003100_1103():
    """State 0,2,3"""
    assert t309003100_x4()
    """State 1"""
    EndMachine(1103)
    Quit()

def t309003100_2000():
    """State 0,2,3"""
    assert t309003100_x5(z5=10, z6=12)
    """State 1"""
    EndMachine(2000)
    Quit()

def t309003100_x0():
    """State 0,1"""
    if GetEventFlag(3685):
        """State 3"""
        assert t309003100_x6()
    elif GetEventFlag(3686):
        """State 10"""
        assert t309003100_x50()
    elif GetEventFlag(3687):
        """State 7"""
        assert t309003100_x35()
    elif GetEventFlag(3688):
        """State 4"""
        assert t309003100_x9()
    elif GetEventFlag(3689):
        """State 5"""
        assert t309003100_x10()
    elif GetEventFlag(3690):
        """State 8"""
        assert t309003100_x36()
    elif GetEventFlag(3691) or GetEventFlag(3694):
        """State 9"""
        assert t309003100_x37()
    elif GetEventFlag(3692):
        """State 6"""
        assert t309003100_x13()
    elif GetEventFlag(3693):
        """State 11"""
        assert t309003100_x52()
    else:
        """State 2"""
        pass
    """State 12"""
    return 0

def t309003100_x1():
    """State 0,1"""
    if GetEventFlag(3685) and not GetEventFlag(31008521):
        """State 2,5"""
        Label('L0')
    elif GetEventFlag(3691) and not GetEventFlag(31008523):
        """State 3"""
        Goto('L0')
    elif GetEventFlag(3685) and not GetEventFlag(31009215):
        """State 6,7"""
        # talk:30982100:"There's a special circle, for rotten thieves like you."
        assert t309003100_x87(text1=30982100, mode3=1)
    else:
        """State 4,8"""
        # talk:30982000:"Try not to be so slow on the uptake, eh."
        assert t309003100_x87(text1=30982000, mode3=1)
    """State 9"""
    return 0

def t309003100_x2():
    """State 0"""
    if GetEventFlag(3690):
        """State 6"""
        """State 7"""
        pass
    elif not GetEventFlag(31002701):
        """State 2,1"""
        SetEventFlag(31002701, FlagState.On)
        """State 8"""
        # talk:30980000:"Ngh!"
        # talk:30980001:"What are you playing at? That bloody well hurts!"
        assert t309003100_x87(text1=30980000, mode3=1)
    elif not GetEventFlag(31002707):
        """State 3,5"""
        SetEventFlag(31002707, FlagState.On)
        """State 9"""
        # talk:30980200:"What's wrong with you?"
        # talk:30980201:"It's me, Patches. Patches!"
        # talk:30980202:"Enough now, stop!"
        assert t309003100_x87(text1=30980200, mode3=1)
    else:
        """State 4"""
        pass
    """State 10"""
    return 0

def t309003100_x3():
    """State 0"""
    if GetEventFlag(3685):
        """State 2"""
        call = t309003100_x32()
        if call.Done():
            pass
        elif GetEventFlag(31000800):
            """State 4"""
            Label('L0')
            assert t309003100_x34()
    elif GetEventFlag(3691):
        """State 3"""
        call = t309003100_x33()
        if call.Done():
            pass
        elif GetEventFlag(31000850):
            Goto('L0')
    else:
        Goto('L0')
    """State 1"""
    Quit()
    """Unused"""
    """State 5"""
    return 0

def t309003100_x4():
    """State 0,1"""
    if GetEventFlag(3690):
        """State 2,5"""
        # talk:30990002:" "
        assert t309003100_x87(text1=30990002, mode3=1)
    else:
        """State 3,4"""
        # talk:30981000:"Well... It was bound to happen some day..."
        # talk:30981001:"What a shit show..."
        def WhilePaused():
            GiveSpEffectToPlayer(9646)
        assert t309003100_x87(text1=30981000, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
    """State 6"""
    return 0

def t309003100_x5(z5=10, z6=12):
    """State 0"""
    while True:
        """State 1"""
        if GetEventFlag(3685):
            """State 3"""
            call = t309003100_x29(val11=10, z12=12)
            if call.Done():
                break
            elif not GetEventFlag(3685):
                pass
        elif GetEventFlag(3686):
            """State 4"""
            call = t309003100_x44(val9=10, z10=12)
            if call.Done():
                break
            elif not GetEventFlag(3686):
                pass
        elif GetEventFlag(3687):
            """State 5"""
            call = t309003100_x45(val8=10, z9=12)
            if call.Done():
                break
            elif not GetEventFlag(3687):
                pass
        elif GetEventFlag(3688) or GetEventFlag(3693):
            """State 6"""
            call = t309003100_x46(val7=10, z8=12)
            if call.Done():
                break
            elif not GetEventFlag(3688) and not GetEventFlag(3693):
                pass
        elif GetEventFlag(3689):
            """State 7"""
            call = t309003100_x47(z13=10, z14=12)
            if call.Done():
                break
            elif not GetEventFlag(3689):
                pass
        elif GetEventFlag(3690):
            """State 8"""
            call = t309003100_x43(z15=10, z16=12)
            def WhilePaused():
                GiveSpEffectToSelfIf(GetEventFlag(1039549206) and not GetEventFlag(1039549207), 9601)
            if call.Done():
                break
            elif not GetEventFlag(3690):
                pass
        elif GetEventFlag(3691) or GetEventFlag(3694):
            """State 9"""
            call = t309003100_x30(val10=10, z11=12)
            if call.Done():
                break
            elif not GetEventFlag(3691) and not GetEventFlag(3694):
                pass
        elif GetEventFlag(3692):
            """State 10"""
            call = t309003100_x48(val6=10, z7=12)
            if call.Done():
                break
            elif not GetEventFlag(3692):
                pass
        else:
            """State 2"""
            assert GetEventFlagValue(3685, 13) > 1
    """State 11"""
    return 0

def t309003100_x6():
    """State 0,6"""
    assert t309003100_x54()
    """State 1"""
    if not GetEventFlag(31009206):
        """State 3,4"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t309003100_x14()
    else:
        """State 2,5"""
        # talk:30900900:"Don't forget to pop back for another visit, friend."
        # talk:30900901:"I'll be ready to wheel and deal, come next time."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t309003100_x86(text2=30900900, mode4=1)
    """State 7"""
    return 0

def t309003100_x7():
    """State 0,1"""
    if not GetEventFlag(31009234) and GetEventFlag(31008522):
        """State 2"""
        if not GetEventFlag(31009231):
            """State 3,16"""
            # talk:30905000:"Ah, oh... How in blazes... You're alive."
            # talk:30905001:"You had me proper scared. Poofing away in a flash like that."
            # talk:30905002:"Maybe it's a sign to keep your mitts off what's not rightly yours, hmm?"
            # talk:30905003:"But I'll forgive you. View it as a learning experience."
            # talk:30905004:"At any rate, it's nice just to see you safe."
            # talk:30905005:"And don't miss all the bargains, here at Patches' Emporium!"
            assert t309003100_x86(text2=30905000, mode4=1)
        else:
            """State 4,17"""
            # talk:30905100:"Ah, oh... How in blazes... You're alive."
            # talk:30905101:"You had me proper scared. Poofing away in a flash like that."
            # talk:30905102:"Who on earth spends their time booby-trapping treasure chests?"
            # talk:30905103:"No way I could've known, but still, I apologise. It's all very unfortunate."
            # talk:30905104:"At any rate, it's nice just to see you safe."
            # talk:30905105:"And don't miss all the bargains, here at Patches' Emporium!"
            assert t309003100_x86(text2=30905100, mode4=1)
        """State 10"""
        SetEventFlag(31009234, FlagState.On)
        """State 24"""
        assert t309003100_x53()
        """State 13"""
        Label('L0')
        SetEventFlag(31009207, FlagState.Off)
        """State 14"""
        Label('L1')
        SetEventFlag(31002708, FlagState.On)
    elif not GetEventFlag(31009229) and not GetEventFlag(31008522):
        """State 5,18"""
        # talk:30902000:"Well, nice of you to drop in, finally."
        # talk:30902001:"It's all a bit ad hoc, but I'm sure you'll find something."
        # talk:30902002:"And welcome to Patches' Emporium."
        # talk:30902003:"Where you won't need a refund, 'cause everything's top notch."
        assert t309003100_x86(text2=30902000, mode4=1)
        """State 11"""
        SetEventFlag(31009229, FlagState.On)
        Goto('L0')
    elif GetEventFlag(31002710) and not GetEventFlag(31002712):
        """State 6,19"""
        # talk:30984100:"So. Do you need something from me?"
        assert t309003100_x86(text2=30984100, mode4=1)
        """State 12"""
        SetEventFlag(31002712, FlagState.On)
        Goto('L0')
    elif not GetEventFlag(31002708) and GetEventFlag(31009207):
        """State 7,20"""
        # talk:30983000:"Well, it looks like you've seen the error of your ways."
        # talk:30983001:"..."
        # talk:30983002:"Water under the bridge. Am I wrong?"
        # talk:30983003:"We'll call it a momentary lapse of judgment. "All's well", as you know."
        # talk:30983004:"So, what can I do you for today?"
        assert t309003100_x86(text2=30983000, mode4=1)
        Goto('L0')
    elif GetEventFlag(31009242) and GetEventFlag(31009234) and not GetEventFlag(31002708):
        """State 8,21"""
        # talk:30906000:"Oh yes, by the way. I'm saying goodbye to the old cave."
        # talk:30906001:"I'm untethered, by nature, and It's about time that I moved on."
        # talk:30906002:"No worries, the old gang will inherit the shop."
        # talk:30906003:"They may not speak a word, but they never forget a face."
        # talk:30906004:"Spare them some coin after I'm gone, eh?"
        assert t309003100_x86(text2=30906000, mode4=1)
        Goto('L1')
    else:
        """State 9,22"""
        assert t309003100_x20(flag9=31002708)
    """State 23"""
    assert t309003100_x38()
    """State 15"""
    assert t309003100_x15()
    """State 25"""
    return 0

def t309003100_x8():
    """State 0,1"""
    if not GetEventFlag(1038419255):
        """State 2,12"""
        # talk:30907000:"Oh, well! It's been a long while."
        # talk:30907001:"It's me. Patches the Untethered."
        # talk:30907002:"I'm still in business, if you can believe it."
        # talk:30907003:"Now I'm my only supplier, so I haven't got much, but everything here is top notch."
        # talk:30907004:"Patches' Emporium, now open in Raya Lucaria."
        assert t309003100_x86(text2=30907000, mode4=1)
        """State 4"""
        SetEventFlag(1038419255, FlagState.On)
        """State 9"""
        Label('L0')
        SetEventFlag(1038419265, FlagState.Off)
        """State 7"""
        SetEventFlag(1037422730, FlagState.On)
    elif GetEventFlag(14009300) and GetEventFlag(1038419259) and not GetEventFlag(1038419266):
        """State 10,17"""
        # talk:30909000:"Well, fancy meeting you here."
        # talk:30909001:"Hold on, don't you say a word, my friend."
        # talk:30909002:"I spoke no lie, not a one."
        # talk:30909003:"You were trapped inside a volcano, no mistake,"
        # talk:30909004:"but the Erdtree was right outside. You just had to spring yourself out."
        # talk:30909005:"I'm willing to admit. I could have been more clear."
        # talk:30909006:"But I did not lie, and you're perfectly unscathed. All's well that ends well, right?"
        assert t309003100_x86(text2=30909000, mode4=1)
        """State 11"""
        SetEventFlag(1038419266, FlagState.On)
        """State 18"""
        assert t309003100_x53()
        Goto('L0')
    elif GetEventFlag(1037422732) and not GetEventFlag(1037422734):
        """State 5,15"""
        # talk:30984100:"So. Do you need something from me?"
        assert t309003100_x86(text2=30984100, mode4=1)
        """State 8"""
        SetEventFlag(1037422732, FlagState.On)
        Goto('L0')
    elif not GetEventFlag(1037422730) and GetEventFlag(1038419265):
        """State 6,16"""
        # talk:30983000:"Well, it looks like you've seen the error of your ways."
        # talk:30983001:"..."
        # talk:30983002:"Water under the bridge. Am I wrong?"
        # talk:30983003:"We'll call it a momentary lapse of judgment. "All's well", as you know."
        # talk:30983004:"So, what can I do you for today?"
        assert t309003100_x86(text2=30983000, mode4=1)
        Goto('L0')
    else:
        """State 3,13"""
        assert t309003100_x20(flag9=1037422730)
    """State 14"""
    assert t309003100_x19()
    """State 19"""
    return 0

def t309003100_x9():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90300, -1)
    assert t309003100_x22()
    """State 2"""
    return 0

def t309003100_x10():
    """State 0,1"""
    if not GetEventFlag(16000800):
        """State 2"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t309003100_x24()
    else:
        """State 3"""
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t309003100_x25()
    """State 4"""
    return 0

def t309003100_x11():
    """State 0,2"""
    if not GetEventFlag(1039549205):
        """State 3,5"""
        # talk:30916000:"Ah, oh, you again..."
        # talk:30916001:"A shame you had to see me like this..."
        # talk:30916002:"Ohh, I had a bit of a slip-up, that's all."
        # talk:30916003:"I should have stuck to what I know best..."
        # talk:30916004:"No matter. I know I-I can trust you."
        # talk:30916005:"Gullible, yes, but a good soul."
        # talk:30916006:"Make certain that Tanith gets this."
        assert t309003100_x86(text2=30916000, mode4=1)
        """State 1"""
        SetEventFlag(1039549205, FlagState.On)
        """State 6"""
        # lot:101810:Dancer's Castanets
        assert t309003100_x59(lot1=101810)
        """State 8"""
        # talk:30916008:"Oh, it's nothing, it's just... Makes me sick to see her all bent out of shape."
        # talk:30916009:"C'mon, Tanith, back on your high horse, where you belong."
        assert t309003100_x86(text2=30916008, mode4=1)
    else:
        """State 4,7"""
        SetEventFlag(1039549206, FlagState.On)
        # talk:30916100:"You're able, then?"
        # talk:30916101:"Then I can rest easy, my friend..."
        assert t309003100_x86(text2=30916100, mode4=1)
    """State 9"""
    return 0

def t309003100_x12():
    """State 0,12"""
    assert t309003100_x55()
    """State 1"""
    if not GetEventFlag(31009255):
        """State 2,9"""
        # talk:30917500:"Ahhh..."
        # talk:30917501:"It's been ages since I've seen you."
        # talk:30917502:"I didn't even realise it was you."
        # talk:30917503:"Took you for a demi-human, or some such."
        # talk:30917504:"You know how it is, just an innocent mistake."
        # talk:30917505:"Water under the bridge, eh, back to business as usual?"
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t309003100_x86(text2=30917500, mode4=1)
        """State 5"""
        SetEventFlag(31009255, FlagState.On)
        """State 8"""
        Label('L0')
        SetEventFlag(31009266, FlagState.Off)
    elif GetEventFlag(31009255) and GetEventFlag(31009266):
        """State 7,13"""
        # talk:30983010:"Well, it looks like you've seen the error of your ways."
        # talk:30983011:"..."
        # talk:30983012:"Water under the bridge. Am I wrong?"
        # talk:30983013:"We'll call it a momentary lapse of judgment. "All's well", as you know."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t309003100_x86(text2=30983010, mode4=1)
        Goto('L0')
    elif not GetEventFlag(31009256):
        """State 3,10"""
        # talk:30917600:"Hell's bells..."
        # talk:30917601:"This bandit business is hardly what it's cracked up to be..."
        # talk:30917602:"Especially if we keep running into the likes of you..."
        # talk:30917603:"...Maybe I'll set up another shop with the lads..."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t309003100_x86(text2=30917600, mode4=1)
        """State 6"""
        SetEventFlag(31009256, FlagState.On)
    else:
        """State 4,11"""
        # talk:30917700:"...Maybe I'll set up another shop with the lads..."
        def WhilePaused():
            RequestAnimation(90300, -1)
        assert t309003100_x86(text2=30917700, mode4=1)
    """State 14"""
    return 0

def t309003100_x13():
    """State 0,13"""
    assert t309003100_x51()
    """State 1"""
    ClearTalkActionState()
    ClearPreviousMenuSelection()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 3"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000011:"Sell"
        AddTalkListData(2, 20000011, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 9"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 5,10"""
            OpenRegularShop(100100, 100124)
            """State 11"""
            call = t309003100_x21()
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 6,8"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        else:
            """State 7,12"""
            assert t309003100_x31()
            """State 14"""
            return 0

def t309003100_x14():
    """State 0,9"""
    # talk:30900600:"Ahhh..."
    # talk:30900601:"Well, what do you know? You're Tarnished, like me."
    # talk:30900602:"Now, how did I get that wrong?"
    # talk:30900603:"I took you for a demi-human, or some such."
    # talk:30900604:"An innocent mistake, I assure you."
    # talk:30900605:"Well, water under the bridge. Now we're squared up, how about we play nice from now on?"
    assert t309003100_x86(text2=30900600, mode4=1)
    """State 1"""
    ClearTalkListData()
    ClearPreviousMenuSelection()
    """State 2"""
    # action:23091000:"Forgive and forget"
    AddTalkListData(1, 23091000, -1)
    # action:23091001:"Some things can't be forgiven"
    AddTalkListData(2, 23091001, -1)
    """State 3"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 5,10"""
        # talk:30900700:"A true man of reason. Just what I like about you."
        # talk:30900701:"I'm Patches. Patches the Untethered."
        # talk:30900702:"Tarnished, like you, only, free-spirited. Nomadic, you might say."
        # talk:30900703:"Only for now, those retired-soldiers-turned-bandits they're paying for my gruel."
        # talk:30900704:"In exchange for my, well, showing them the ropes."
        # talk:30900705:"But honestly... this looting racket is bloody terrifying."
        # talk:30900706:"Frankly, I'm ready to wash my hands clean. Maybe set up a legitimate shop."
        # talk:30900707:"So, don't be a stranger, eh?"
        # talk:30900708:"I'll be ready to wheel and deal, come next time."
        # talk:30900709:"Ha ha ha..."
        assert t309003100_x86(text2=30900700, mode4=1)
        """State 8"""
        Label('L0')
        SetEventFlag(31009206, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 6,11"""
        # talk:30900800:"Slow down, son..."
        # talk:30900801:"What's the matter? This simply isn't like you."
        # talk:30900802:"You've always known an innocent mistake when you see one."
        # talk:30900803:"Well, suit yourself."
        # talk:30900804:"I'm Patches. Patches the Untethered."
        # talk:30900805:"Tarnished, like you, only, free-spirited. Nomadic, you might say."
        # talk:30900806:"Only for now, those retired-soldiers-turned-bandits are paying for my gruel."
        # talk:30900807:"In exchange for my, well, showing them the ropes."
        # talk:30900808:"But honestly... this looting racket is bloody terrifying."
        # talk:30900809:"I'm ready to wash my hands clean. Maybe set up a legitimate shop."
        # talk:30900810:"So, don't be a stranger, eh?"
        # talk:30900811:"I'll be ready to wheel and deal, come next time."
        # talk:30900812:"Ha ha ha..."
        assert t309003100_x86(text2=30900800, mode4=1)
        Goto('L0')
    else:
        """State 7"""
        pass
    """State 12"""
    return 0

def t309003100_x15():
    """State 0,1"""
    ClearTalkActionState()
    ClearPreviousMenuSelection()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 14"""
        assert t309003100_x39()
        """State 3"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000011:"Sell"
        AddTalkListData(2, 20000011, -1)
        # action:23090000:"About the bandits"
        AddTalkListDataIf(GetEventFlag(31009243), 3, 23090000, -1)
        # action:23090001:"That chest..."
        AddTalkListDataIf(GetEventFlag(31009244), 3, 23090001, -1)
        # action:23090002:"Talk"
        AddTalkListDataIf(GetEventFlag(31009245), 3, 23090002, -1)
        # action:23090003:"What you spoke of before"
        AddTalkListDataIf(GetEventFlag(31009246), 3, 23090003, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 10"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 5,11"""
            OpenRegularShop(100100, 100124)
            """State 13"""
            call = t309003100_x17()
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 7,6"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 3:
            """State 8,12"""
            assert t309003100_x16()
        else:
            """State 9,15"""
            assert t309003100_x18()
            """State 16"""
            return 0

def t309003100_x16():
    """State 0,1"""
    if GetEventFlag(31009243):
        """State 3,11"""
        # talk:30902400:"Yeah, I had those bandits make a clean break."
        # talk:30902401:"Now they're all suppliers, and good ones at that."
        # talk:30902402:"I mean, they don't understand a word I'm saying,"
        # talk:30902403:"but it hardly matters, we have a natural connection."
        # talk:30902404:"They're all foot soldiers. Survivors of a defeated army."
        # talk:30902405:"Worked to the bone by their high-and-mighty lord, only to be thrown out with the rubbish."
        # talk:30902406:"...It's the same old story, everywhere I go. Ah, to hell with it all."
        assert t309003100_x86(text2=30902400, mode4=1)
        """State 2"""
        SetEventFlag(31009230, FlagState.On)
    elif GetEventFlag(31009244):
        """State 4,12"""
        # talk:30902500:"Hm? Wondering what's inside the treasure chest?"
        # talk:30902501:"Well, it's uh, nothing too special."
        # talk:30902502:"Just something I'm saving as thanks, for a very valuable customer..."
        # talk:30902503:"But then again, it would fetch some spectacular coin..."
        # talk:30902504:"And besides, this valuable customer could be a long time coming..."
        # talk:30902505:"Eh? Everything is give and take, give and take."
        assert t309003100_x86(text2=30902500, mode4=1)
        """State 7"""
        SetEventFlag(31009228, FlagState.On)
        """State 10"""
        SetEventFlag(31002706, FlagState.On)
    elif GetEventFlag(31009245):
        """State 5,13"""
        # talk:30904100:"By the way, friend..."
        # talk:30904101:"You've really been there for me, through thick and thin."
        # talk:30904102:"And so, I've made up my mind. I bequeath that chest to you."
        # talk:30904103:"An extra-special thanks, for an extra-special customer."
        assert t309003100_x86(text2=30904100, mode4=1)
        """State 8"""
        SetEventFlag(31009231, FlagState.On)
    else:
        """State 6,14"""
        # talk:30904200:"What's wrong? I've made up my mind."
        # talk:30904201:"The treasure chest is yours, in word and deed."
        # talk:30904202:"Sure, it may be worth its weight in gold."
        # talk:30904203:"But a Patches Promise? Well, that's priceless!"
        assert t309003100_x86(text2=30904200, mode4=1)
        """State 9"""
        SetEventFlag(31009235, FlagState.On)
    """State 15"""
    return 0

def t309003100_x17():
    """State 0,1"""
    assert DidYouDoSomethingInTheMenu(0)
    """State 3"""
    SetEventFlag(31009225, FlagState.Off)
    SetEventFlag(31009226, FlagState.Off)
    """State 2"""
    if not GetEventFlag(31002705):
        pass
    else:
        Goto('L0')
    """State 6,7"""
    SetEventFlag(31002705, FlagState.On)
    """State 8"""
    if not GetEventFlag(31009236):
        """State 9,12"""
        SetEventFlag(31009236, FlagState.On)
    elif not GetEventFlag(31009237):
        """State 10,13"""
        SetEventFlag(31009237, FlagState.On)
    else:
        """State 11,14"""
        SetEventFlag(31009238, FlagState.On)
    """State 15"""
    Quit()
    """State 4"""
    Label('L0')
    """State 5"""
    Quit()
    """Unused"""
    """State 16"""
    return 0

def t309003100_x18():
    """State 0,1"""
    if GetEventFlag(31009226) and not DidYouDoSomethingInTheMenu(0):
        """State 6,9"""
        # talk:30902300:"Stingy little beggar..."
        # talk:30902301:"Try to find it in your heart next time, eh?"
        assert t309003100_x86(text2=30902300, mode4=1)
    else:
        """State 2"""
        if DidYouDoSomethingInTheMenu(0):
            """State 3"""
            pass
        elif not GetEventFlag(31009225):
            """State 4,7"""
            SetEventFlag(31009225, FlagState.On)
        else:
            """State 5,8"""
            SetEventFlag(31009226, FlagState.On)
        """State 10"""
        # talk:30902200:"Cheers for that."
        assert t309003100_x86(text2=30902200, mode4=1)
    """State 11"""
    return 0

def t309003100_x19():
    """State 0,1"""
    ClearPreviousMenuSelection()
    ClearTalkActionState()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 15"""
        assert t309003100_x40()
        """State 3"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000011:"Sell"
        AddTalkListData(2, 20000011, -1)
        # action:23090004:"Speaking of..."
        AddTalkListDataIf(not GetEventFlag(1038419258), 3, 23090004, -1)
        # action:23090006:"Talk"
        AddTalkListDataIf(GetEventFlag(1038419262), 4, 23090006, -1)
        # action:23090007:"What you spoke of before"
        AddTalkListDataIf(GetEventFlag(1038419263), 4, 23090007, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 10"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 5,11"""
            OpenRegularShop(100100, 100124)
            """State 14"""
            call = t309003100_x21()
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 6,9"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 3:
            """State 7,18"""
            # talk:30907300:"By the way, have you met that girl Rya?"
            # talk:30907301:"She's a strange one, but I believe she was in need of help."
            # talk:30907302:"Not that it's any of my business, but..."
            # talk:30907303:"If she rings your bell, why not lend her an ear?"
            assert t309003100_x86(text2=30907300, mode4=1)
            """State 13"""
            SetEventFlag(1038419258, FlagState.On)
        elif GetTalkListEntryResult() == 4:
            """State 12,16"""
            assert t309003100_x41()
        else:
            """State 8,17"""
            assert t309003100_x18()
            """State 19"""
            return 0

def t309003100_x20(flag9=_):
    """State 0,1"""
    if not GetEventFlag(flag9):
        """State 2,5"""
        # talk:30902100:"Hello, again. Welcome to Patches' Emporium."
        assert t309003100_x86(text2=30902100, mode4=1)
        """State 4"""
        SetEventFlag(flag9, FlagState.On)
    else:
        """State 3,6"""
        # talk:30902600:"Forgot something on your shopping list?"
        # talk:30902601:"No, no trouble to me."
        assert t309003100_x86(text2=30902600, mode4=1)
    """State 7"""
    return 0

def t309003100_x21():
    """State 0,1"""
    assert DidYouDoSomethingInTheMenu(0)
    """State 2"""
    SetEventFlag(31009225, FlagState.Off)
    SetEventFlag(31009226, FlagState.Off)
    """State 3"""
    Quit()
    """Unused"""
    """State 4"""
    return 0

def t309003100_x22():
    """State 0,1"""
    if not GetEventFlag(1037549206):
        """State 2,7"""
        # talk:30910100:"Oh, erm, hello, yes."
        # talk:30910101:"Strange place for a chance encounter, eh?"
        # talk:30910102:"Thought I could use a rest. Don't mind me, go about your business."
        # talk:30910103:"Right, over there, see that? Something's shimmering, I swear."
        assert t309003100_x86(text2=30910100, mode4=1)
        """State 4"""
        SetEventFlag(1037549206, FlagState.On)
        """State 6"""
        Label('L0')
        SetEventFlag(1037549209, FlagState.Off)
    elif GetEventFlag(1037549206) and GetEventFlag(1037549209):
        """State 5,8"""
        # talk:30983010:"Well, it looks like you've seen the error of your ways."
        # talk:30983011:"..."
        # talk:30983012:"Water under the bridge. Am I wrong?"
        # talk:30983013:"We'll call it a momentary lapse of judgment. "All's well", as you know."
        assert t309003100_x86(text2=30983010, mode4=1)
        Goto('L0')
    else:
        """State 3,9"""
        # talk:30910200:"What is it? Oh, don't mind me. Off you trot."
        # talk:30910201:"Right over there, see that? Something's shimmering, I swear."
        assert t309003100_x86(text2=30910200, mode4=1)
    """State 10"""
    return 0

def t309003100_x23():
    """State 0,1"""
    if not GetEventFlag(1037549207):
        """State 2,7"""
        # talk:30911000:"Oh, my, well, here you are again."
        # talk:30911001:"So sorry for that. I meant to warn you, but whoops! There you went."
        # talk:30911002:"Despite my best intentions, I've done you wrong, I have."
        # talk:30911003:"But here you are, standing tall and proud. All's well that ends well, eh."
        # talk:30911004:"And my warning was spot-on, you tell me different!"
        # talk:30911005:"Stay clear of Volcano Manor, end of discussion."
        # talk:30911006:"I heard the brutes there hunt Tarnished like animals."
        assert t309003100_x86(text2=30911000, mode4=1)
        """State 5"""
        SetEventFlag(1037549207, FlagState.On)
        """State 10"""
        assert t309003100_x53()
        """State 6"""
        Label('L0')
        SetEventFlag(1037549209, FlagState.Off)
    elif GetEventFlag(1037549207) and GetEventFlag(1037549209):
        """State 3,8"""
        # talk:30983010:"Well, it looks like you've seen the error of your ways."
        # talk:30983011:"..."
        # talk:30983012:"Water under the bridge. Am I wrong?"
        # talk:30983013:"We'll call it a momentary lapse of judgment. "All's well", as you know."
        assert t309003100_x86(text2=30983010, mode4=1)
        Goto('L0')
    else:
        """State 4,9"""
        # talk:30911005:"Stay clear of Volcano Manor, end of discussion."
        # talk:30911006:"I heard the brutes there hunt Tarnished like animals."
        assert t309003100_x86(text2=30911005, mode4=1)
    """State 11"""
    return 0

def t309003100_x24():
    """State 0,1"""
    if not GetEventFlag(16009355) and not GetEventFlag(16009207):
        """State 2,10"""
        # talk:30912010:"Well, you've joined the Manor, eh?"
        # talk:30912011:"I don't believe it. Didn't think you had it in you."
        # talk:30912012:"All good, though. We're on the same side, now."
        # talk:30912013:"We'll do good work together."
        assert t309003100_x86(text2=30912010, mode4=1)
        """State 6"""
        Label('L0')
        SetEventFlag(16009355, FlagState.On)
    elif not GetEventFlag(16009355) and GetEventFlag(16009207):
        """State 3,11"""
        # talk:30912000:"Well, you've joined the Manor, eh?"
        # talk:30912001:"I don't believe it. Didn't think you had it in you."
        # talk:30912002:"And here I thought Rya was barking up the wrong tree..."
        # talk:30912003:"All good, though. We're on the same side, now."
        # talk:30912004:"We'll do good work together."
        assert t309003100_x86(text2=30912000, mode4=1)
        Goto('L0')
    elif GetEventFlag(16009356) and GetEventFlag(16009216) and not GetEventFlag(16009357):
        """State 8,15"""
        assert t309003100_x28()
    elif not GetEventFlag(16009356):
        """State 4,12"""
        # talk:30912100:"Oh, and of course, we can do business, if you like."
        # talk:30912101:"Patches' Emporium at the Volcano Manor. Specially for you."
        assert t309003100_x86(text2=30912100, mode4=1)
        """State 7"""
        SetEventFlag(16009356, FlagState.On)
        """State 9"""
        SetEventFlag(16002720, FlagState.On)
        """State 13"""
        Label('L1')
        assert t309003100_x26()
    else:
        """State 5,14"""
        assert t309003100_x20(flag9=16002720)
        Goto('L1')
    """State 16"""
    return 0

def t309003100_x25():
    """State 0,1"""
    if not GetEventFlag(16009359):
        """State 2,6"""
        # talk:30915000:"Now you've gone and killed Rykard?"
        # talk:30915001:"You scheming little bastard."
        # talk:30915002:"Cripes, you make this nonsense seem, well, less nonsensical..."
        # talk:30915003:"Perhaps a Tarnished will be Elden Lord after all..."
        # talk:30915004:"But for now, this Manor is finished."
        # talk:30915005:"The demigod beast is slain, and Tanith has lost her head."
        # talk:30915006:"A fine mess, but how else could it end when daddy ambition is head over heels courting lady blasphemy."
        # talk:30915007:"Heh heh...ha ha..."
        # talk:30915008:"Well, here I am. Untethered, once again."
        # talk:30915009:"Good-bye, my friend."
        assert t309003100_x86(text2=30915000, mode4=1)
        """State 4"""
        SetEventFlag(16009359, FlagState.On)
    else:
        """State 3,5"""
        # talk:30915100:"What is it?"
        # talk:30915101:"Oh, come to make a parting donation to Patches' Emporium?"
        assert t309003100_x86(text2=30915100, mode4=1)
        """State 7"""
        assert t309003100_x26()
    """State 8"""
    return 0

def t309003100_x26():
    """State 0,1"""
    ClearPreviousMenuSelection()
    ClearTalkActionState()
    while True:
        """State 2"""
        ClearTalkListData()
        """State 15"""
        assert t309003100_x42()
        """State 3"""
        # action:20000010:"Purchase"
        AddTalkListData(1, 20000010, -1)
        # action:20000011:"Sell"
        AddTalkListData(2, 20000011, -1)
        # action:23090008:"About the previous request"
        AddTalkListDataIf(GetEventFlag(16009362), 3, 23090008, -1)
        # action:23090009:"About the previous request"
        AddTalkListDataIf(GetEventFlag(16009363), 3, 23090009, -1)
        # action:23090010:"The request is done"
        AddTalkListDataIf(GetEventFlag(16009364), 3, 23090010, -1)
        # action:23090011:"About Patches"
        AddTalkListDataIf(GetEventFlag(16009365), 3, 23090011, -1)
        # action:23090012:"What about my reward?"
        AddTalkListDataIf(GetEventFlag(16009366), 3, 23090012, -1)
        # action:20000009:"Leave"
        AddTalkListData(9, 20000009, -1)
        """State 10"""
        ShowShopMessage(TalkOptionsType.Regular)
        assert not (CheckSpecificPersonMenuIsOpen(1, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 4"""
        if GetTalkListEntryResult() == 1:
            """State 5,11"""
            OpenRegularShop(100100, 100124)
            """State 12"""
            call = t309003100_x21()
            assert not (CheckSpecificPersonMenuIsOpen(5, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 2:
            """State 6,9"""
            OpenSellShop(-1, -1)
            assert not (CheckSpecificPersonMenuIsOpen(6, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        elif GetTalkListEntryResult() == 3:
            """State 7,14"""
            assert t309003100_x27()
        else:
            """State 8,13"""
            assert t309003100_x18()
            """State 16"""
            return 0

def t309003100_x27():
    """State 0,1"""
    if GetEventFlag(16009362):
        """State 2,11"""
        # talk:30913200:"What's the matter? Having trouble nabbing your prey?"
        # talk:30913201:"Well, I wouldn't go asking for help so soon."
        # talk:30913202:"We're not here to make your life easier."
        # talk:30913203:"Do you remember your vow to Tanith? To rise against the Erdtree."
        # talk:30913204:"Dare I say your heart was never in it to begin with?"
        assert t309003100_x86(text2=30913200, mode4=1)
        """State 7"""
        Label('L0')
        SetEventFlag(16009360, FlagState.On)
    elif GetEventFlag(16009363):
        """State 3,12"""
        # talk:30913300:"What's the matter? Having trouble nabbing your prey?"
        # talk:30913301:"Well, I wouldn't go asking for help so soon."
        # talk:30913302:"We're not here to make your life easier."
        # talk:30913303:"Do you remember your vow to Tanith? To rise against the Erdtree."
        # talk:30913304:"You and Diallos both. Perhaps your hearts were never in it to begin with?"
        assert t309003100_x86(text2=30913300, mode4=1)
        Goto('L0')
    elif GetEventFlag(16009364):
        """State 4,13"""
        # talk:30913400:"You hunted down Tragoth?"
        # talk:30913401:"Are you certain?"
        # talk:30913402:"No, it's quite alright, fine work, indeed."
        # talk:30913403:"I'll give Tanith the news."
        # talk:30913404:"Have some rest, by all means."
        assert t309003100_x86(text2=30913400, mode4=1)
        """State 6"""
        SetEventFlag(16009358, FlagState.On)
        SetEventFlag(16002721, FlagState.On)
    elif GetEventFlag(16009366):
        """State 5,14"""
        # talk:30913600:"Hmph."
        # talk:30913601:"Sharper than you seem, aren't you..."
        # talk:30913602:"I was just holding onto it for you, you know."
        # talk:30913603:"Here you go. The reward for hunting Tragoth. All yours."
        assert t309003100_x86(text2=30913600, mode4=1)
        """State 8"""
        SetEventFlag(16009367, FlagState.On)
        """State 16"""
        # lot:101820:Magma Whip Candlestick
        assert t309003100_x59(lot1=101820)
    else:
        """State 9,15"""
        # talk:30913500:"Are you surprised? That I belong to the Volcano Manor."
        # talk:30913501:"I always hated the gibberish about lost grace and the laughable Two Fingers."
        # talk:30913502:"I thought I could lend a hand in unmasking the charade."
        # talk:30913503:"Not to mention Tanith has always made me curious."
        # talk:30913504:"I guess her master must really be something, cause she's pretty damn smug about it."
        # talk:30913505:"Even after announcing her blasphemous ambitions, she still stands proud."
        # talk:30913506:"I've never seen a woman quite like her..."
        assert t309003100_x86(text2=30913500, mode4=1)
        """State 10"""
        SetEventFlag(16009361, FlagState.On)
    """State 17"""
    return 0

def t309003100_x28():
    """State 0,2"""
    # talk:30913000:"Ahh, hello, what impeccable timing."
    # talk:30913001:"This is for you."
    assert t309003100_x86(text2=30913000, mode4=1)
    """State 1"""
    SetEventFlag(16009357, FlagState.On)
    """State 3"""
    # lot:101800:Letter to Patches
    assert t309003100_x59(lot1=101800)
    """State 4"""
    # talk:30913100:"You're new here at the Manor."
    # talk:30913101:"But if you complete the request, you can improve your standing."
    # talk:30913102:"Relax, we're old friends. Time's come to pass the torch, right?"
    # talk:30913103:"Go on, break a leg, then."
    # talk:30913104:"Heh heh..."
    assert t309003100_x86(text2=30913100, mode4=1)
    """State 5"""
    return 0

def t309003100_x29(val11=10, z12=12):
    """State 0"""
    while True:
        """State 5"""
        # actionbutton:6000:"Talk"
        call = t309003100_x56(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                              flag4=6000)
        if call.Done():
            break
        elif (GetEventFlag(31009211) and GetEventFlag(31009215) and not GetEventFlag(31009214) and GetDistanceToPlayer()
              < val11):
            """State 1,2"""
            SetEventFlag(31009214, FlagState.On)
            """State 6"""
            # talk:30900500:"Well, finally come around, have you?"
            # talk:30900501:"I knew you would. You're a man of reason, through-and-through."
            # talk:30900502:"Ha ha ha..."
            def WhilePaused():
                GiveSpEffectToPlayer(9646)
            def ExitPause():
                SetEventFlag(31009217, FlagState.On)
            assert t309003100_x87(text1=30900500, mode3=1) and CheckSpecificPersonTalkHasEnded(2)
        elif GetEventFlag(31002709) and not GetEventFlag(31002710) and GetDistanceToPlayer() < 5:
            """State 3,4"""
            SetEventFlag(31002710, FlagState.On)
            """State 7"""
            # talk:30984000:"Okay, I can see you mean it."
            # talk:30984001:"Consider it water under the bridge."
            # talk:30984002:"A momentary lapse of judgment. "All's well", as you know."
            assert t309003100_x87(text1=30984000, mode3=1)
    """State 8"""
    return 0

def t309003100_x30(val10=10, z11=12):
    """State 0"""
    while True:
        """State 5"""
        # actionbutton:6000:"Talk"
        call = t309003100_x56(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                              flag4=6000)
        if call.Done():
            break
        elif (GetEventFlag(31002724) and GetEventFlag(31002728) and not GetEventFlag(31002727) and GetDistanceToPlayer()
              < val10 and not GetEventFlag(31009267)):
            """State 1,2"""
            SetEventFlag(31002727, FlagState.On)
            """State 6"""
            # talk:30917400:"Well, glad to see we're on the same page."
            # talk:30917401:"I'd never cross you, not even close."
            def WhilePaused():
                GiveSpEffectToPlayer(9646)
            def ExitPause():
                SetEventFlag(31009267, FlagState.On)
            assert t309003100_x87(text1=30917400, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
        elif GetEventFlag(31002709) and not GetEventFlag(31002710) and GetDistanceToPlayer() < 5:
            """State 3,4"""
            SetEventFlag(31002710, FlagState.On)
            """State 7"""
            # talk:30984000:"Okay, I can see you mean it."
            # talk:30984001:"Consider it water under the bridge."
            # talk:30984002:"A momentary lapse of judgment. "All's well", as you know."
            assert t309003100_x87(text1=30984000, mode3=1)
    """State 8"""
    return 0

def t309003100_x31():
    """State 0,1"""
    if GetEventFlag(31009226) and not DidYouDoSomethingInTheMenu(0):
        """State 6,9"""
        # talk:30919300:"What, do I have to beg?"
        # talk:30919301:"Give us a coin or two next time around, will you?"
        assert t309003100_x86(text2=30919300, mode4=1)
    else:
        """State 2"""
        if DidYouDoSomethingInTheMenu(0):
            """State 3"""
            pass
        elif not GetEventFlag(31009225):
            """State 4,7"""
            SetEventFlag(31009225, FlagState.On)
        else:
            """State 5,8"""
            SetEventFlag(31009226, FlagState.On)
        """State 10"""
        # talk:30919200:"Cheers for that."
        assert t309003100_x86(text2=30919200, mode4=1)
    """State 11"""
    return 0

def t309003100_x32():
    """State 0"""
    while True:
        """State 5"""
        if not GetEventFlag(31009210) and GetEventFlag(31008521):
            """State 1"""
            assert GetCurrentStateElapsedTime() > 2.5
            """State 2"""
            SetEventFlag(31009210, FlagState.On)
            """State 15"""
            # talk:30900100:"Well, well, well?"
            # talk:30900101:"Thought you'd just help yourself to a man's personal belongings?"
            # talk:30900102:"You scheming little thief. The gods demand repentance!"
            # talk:30900103:"Cough up your coin, all of it!"
            assert t309003100_x87(text1=30900100, mode3=1) and (CheckSpecificPersonTalkHasEnded(2) or GetEventFlag(31002704))
            """State 3,4"""
            SetEventFlag(31009208, FlagState.On)
        elif GetEventFlag(31002704) and not GetEventFlag(31009211):
            """State 6,7"""
            SetEventFlag(31009211, FlagState.On)
            """State 16"""
            # talk:30900200:"Wait, wait, please!"
            # talk:30900201:"I surrender! White flag and all!"
            assert t309003100_x87(text1=30900200, mode3=1)
            """State 9"""
            assert GetCurrentStateElapsedTime() > 2
            """State 8"""
            RemoveMyAggro()
            """State 10"""
            SetEventFlag(31002703, FlagState.On)
        elif not GetEventFlag(31009213) and GetEventFlag(31002713):
            """State 12,14"""
            SetEventFlag(31009213, FlagState.On)
            """State 18"""
            # talk:30900400:"Cripes, are you dense, boy?"
            # talk:30900401:"Fine, have it your way. You'll get what's coming."
            # talk:30900402:"We're about to make out like Bandits, boys!"
            assert t309003100_x87(text1=30900400, mode3=1)
        elif not GetEventFlag(31009212) and GetEventFlag(31009211) and IsPlayerAttacking() and not GetEventFlag(31009213):
            """State 11,13"""
            SetEventFlag(31009212, FlagState.On)
            """State 17"""
            # talk:30900300:"For Pete's sake! I concede!"
            # talk:30900301:"No one likes a bull-headed brute, you know!"
            # talk:30900302:"I yield, yield! You can't harm a yielding man!"
            assert t309003100_x87(text1=30900300, mode3=1)
    """Unused"""
    """State 19"""
    return 0

def t309003100_x33():
    """State 0"""
    while True:
        """State 1"""
        if not GetEventFlag(31009258) and GetEventFlag(31008523):
            """State 2"""
            assert GetCurrentStateElapsedTime() > 2.5
            """State 3"""
            SetEventFlag(31009258, FlagState.On)
            """State 16"""
            # talk:30917000:"Well, well, well?"
            # talk:30917001:"Thought you'd just help yourself to a man's personal belongings?"
            # talk:30917002:"You scheming little thief. The gods demand repentance!"
            # talk:30917003:"Cough up your coin, all of it!"
            assert t309003100_x87(text1=30917000, mode3=1) and (CheckSpecificPersonTalkHasEnded(0) or GetEventFlag(31002721))
        elif GetEventFlag(31009258) and not GetEventFlag(31009257):
            """State 15"""
            pass
        elif GetEventFlag(31002721) and not GetEventFlag(31002724):
            """State 6,7"""
            SetEventFlag(31002724, FlagState.On)
            """State 17"""
            # talk:30917100:"Hm? Wait, don't tell me, is that you?"
            # talk:30917101:"Oh, cripes, please, wait!"
            assert t309003100_x87(text1=30917100, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
            """State 8"""
            SetEventFlag(31002730, FlagState.On)
            """State 18"""
            # talk:30917105:"I surrender! I surrender, I swear!"
            assert t309003100_x87(text1=30917105, mode3=1) and GetCurrentStateElapsedTime() > 0.5
            """State 9"""
            RemoveMyAggro()
            """State 10"""
            SetEventFlag(31002720, FlagState.On)
            continue
        elif not GetEventFlag(31002726) and GetEventFlag(31002722):
            """State 11,12"""
            SetEventFlag(31002726, FlagState.On)
            """State 19"""
            # talk:30917300:"Cripes! Are you dense, mate?"
            # talk:30917301:"What in the world has gotten into you!"
            # talk:30917302:"Fine, have it your way. You'll get what's coming."
            # talk:30917303:"Don't go thinking I'm a soft touch!"
            assert t309003100_x87(text1=30917300, mode3=1)
            continue
        elif not GetEventFlag(31002725) and GetEventFlag(31002724) and IsPlayerAttacking() and not GetEventFlag(31002726):
            """State 13,14"""
            SetEventFlag(31002725, FlagState.On)
            """State 20"""
            # talk:30917200:"Do you even hear me? I said "surrender", loud and clear!"
            # talk:30917201:"No one likes a bull-headed brute!"
            # talk:30917202:"You'd clobber your old mate, then, would you?"
            assert t309003100_x87(text1=30917200, mode3=1)
            continue
        """State 4,5"""
        SetEventFlag(31009257, FlagState.On)
    """Unused"""
    """State 21"""
    return 0

def t309003100_x34():
    """State 0"""
    while True:
        """State 2"""
        if not GetEventFlag(31009205):
            """State 3,6"""
            SetEventFlag(31009205, FlagState.On)
            """State 5"""
            SetEventFlag(31002700, FlagState.On)
            """State 8"""
            # talk:30980300:"Ugh. Hard of hearing, are we?"
            # talk:30980301:"Fine, have it your way. You'll get what's coming!"
            # talk:30980302:"Don't go thinking I'm a soft touch!"
            assert t309003100_x87(text1=30980300, mode3=1) and CheckSpecificPersonTalkHasEnded(2)
            """State 7"""
            assert GetCurrentStateElapsedTime() > 3 and GetPlayerRemainingHP() < 30
        elif GetPlayerRemainingHP() < 30:
            """State 4,9"""
            assert t309003100_x49()
            """State 1"""
            Quit()
    """Unused"""
    """State 10"""
    return 0

def t309003100_x35():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90300, -1)
    assert t309003100_x8()
    """State 2"""
    return 0

def t309003100_x36():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90315, -1)
        GiveSpEffectToSelfIf(GetEventFlag(1039549206) and not GetEventFlag(1039549207), 9601)
    assert t309003100_x11()
    """State 2"""
    return 0

def t309003100_x37():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90300, -1)
    assert t309003100_x12()
    """State 2"""
    return 0

def t309003100_x38():
    """State 0,1"""
    if not GetEventFlag(31009240):
        """State 2,5"""
        SetEventFlag(31009240, FlagState.On)
    elif not GetEventFlag(31009241):
        """State 3,6"""
        SetEventFlag(31009241, FlagState.On)
    else:
        """State 4,7"""
        SetEventFlag(31009242, FlagState.On)
    """State 8"""
    return 0

def t309003100_x39():
    """State 0,7"""
    SetEventFlag(31009243, FlagState.Off)
    SetEventFlag(31009244, FlagState.Off)
    SetEventFlag(31009245, FlagState.Off)
    SetEventFlag(31009246, FlagState.Off)
    """State 1"""
    if not GetEventFlag(31009230):
        """State 2"""
        SetEventFlag(31009243, FlagState.On)
    elif not GetEventFlag(31008522) and GetEventFlag(31009230) and not GetEventFlag(31009228):
        """State 3"""
        SetEventFlag(31009244, FlagState.On)
    elif (not GetEventFlag(31008522) and GetEventFlag(31009242) and GetEventFlag(31009228) and not GetEventFlag(31009231)
          and not GetEventFlag(31002706)):
        """State 4"""
        SetEventFlag(31009245, FlagState.On)
    elif not GetEventFlag(31008522) and GetEventFlag(31009231):
        """State 5"""
        SetEventFlag(31009246, FlagState.On)
    else:
        """State 6"""
        pass
    """State 8"""
    return 0

def t309003100_x40():
    """State 0,3"""
    SetEventFlag(1038419262, FlagState.Off)
    SetEventFlag(1038419263, FlagState.Off)
    """State 1"""
    if not GetEventFlag(1038419259) and not GetEventFlag(14009300):
        """State 2"""
        SetEventFlag(1038419262, FlagState.On)
    elif GetEventFlag(1038419259) and not GetEventFlag(14009300):
        """State 5"""
        SetEventFlag(1038419263, FlagState.On)
    else:
        """State 4"""
        pass
    """State 6"""
    return 0

def t309003100_x41():
    """State 0,1"""
    if GetEventFlag(1038419262):
        """State 2,5"""
        # talk:30908100:"You're...making your way to the Erdtree, no?"
        # talk:30908101:"Well I heard something that might help. A special means of reaching your destination."
        # talk:30908102:"Have you ever seen an iron virgin?"
        # talk:30908103:"The clunky contraptions are whirlwinds of sickles and spiked wheels."
        # talk:30908104:"...but long ago, they were endowed with a spell of transposition."
        # talk:30908105:"And get this. A surviving virgin sits at the bottom of the big waterwheel in the Academy of Raya Lucaria."
        # talk:30908106:"Its transpositional powers fully intact."
        # talk:30908107:"So, right, if you get caught in it on purpose..."
        # talk:30908108:"It'll chuck you out straight at the base of the Erdtree... Or so I'm told..."
        # talk:30908109:"Ha ha...ha ha..."
        assert t309003100_x86(text2=30908100, mode4=1)
        """State 4"""
        SetEventFlag(1038419259, FlagState.On)
    else:
        """State 3,6"""
        # talk:30908200:"Oh yeah, great story isn't it. I'll tell you as many times as you like."
        # talk:30908201:"There's a surviving Iron Virgin at the bottom of the big waterwheel in the Academy of Raya Lucaria."
        # talk:30908202:"And I heard...if you let yourself get caught in it, it'll chuck you out straight at the base of the Erdtree."
        # talk:30908203:"Heh heh...ha ha..."
        assert t309003100_x86(text2=30908200, mode4=1)
    """State 7"""
    return 0

def t309003100_x42():
    """State 0,7"""
    SetEventFlag(16009362, FlagState.Off)
    SetEventFlag(16009363, FlagState.Off)
    SetEventFlag(16009364, FlagState.Off)
    SetEventFlag(16009365, FlagState.Off)
    SetEventFlag(16009366, FlagState.Off)
    """State 1"""
    if not GetEventFlag(16009367) and GetEventFlag(16009358) and not GetEventFlag(16002721):
        """State 9"""
        SetEventFlag(16009366, FlagState.On)
    elif GetEventFlag(16000800):
        """State 8"""
        pass
    elif (GetEventFlag(16009357) and GetEventFlag(39209201) and not GetEventFlag(7606) and not GetEventFlag(3448)
          and not GetEventFlag(3449)):
        """State 2"""
        SetEventFlag(16009362, FlagState.On)
    elif (GetEventFlag(16009357) and GetEventFlag(39209201) and not GetEventFlag(7606) and (GetEventFlag(3448)
          or GetEventFlag(3449))):
        """State 3"""
        SetEventFlag(16009363, FlagState.On)
    elif GetEventFlag(7606) and not GetEventFlag(16009358):
        """State 4"""
        SetEventFlag(16009364, FlagState.On)
    elif not GetEventFlag(16009361):
        """State 5"""
        SetEventFlag(16009365, FlagState.On)
    else:
        """State 6"""
        pass
    """State 10"""
    return 0

def t309003100_x43(z15=10, z16=12):
    """State 0,5"""
    # actionbutton:6000:"Talk"
    call = t309003100_x56(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000)
    if call.Done():
        """State 6"""
        return 0
    elif GetEventFlag(1039549206):
        """State 1"""
        assert DoesSelfHaveSpEffect(9602)
        """State 3"""
        SetEventFlag(1039549207, FlagState.On)
    elif GetEventFlag(1039549207):
        """State 4"""
        pass
    """State 2"""
    Quit()

def t309003100_x44(val9=10, z10=12):
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6000:"Talk"
        call = t309003100_x56(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                              flag4=6000)
        if call.Done():
            break
        elif GetEventFlag(31002709) and not GetEventFlag(31002710) and GetDistanceToPlayer() < val9:
            """State 1,2"""
            SetEventFlag(31002710, FlagState.On)
            """State 4"""
            # talk:30984000:"Okay, I can see you mean it."
            # talk:30984001:"Consider it water under the bridge."
            # talk:30984002:"A momentary lapse of judgment. "All's well", as you know."
            assert t309003100_x87(text1=30984000, mode3=1)
    """State 5"""
    return 0

def t309003100_x45(val8=10, z9=12):
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6000:"Talk"
        call = t309003100_x56(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                              flag4=6000)
        if call.Done():
            break
        elif GetEventFlag(1037422731) and not GetEventFlag(1037422732) and GetDistanceToPlayer() < val8:
            """State 1,2"""
            SetEventFlag(1037422732, FlagState.On)
            """State 4"""
            # talk:30984000:"Okay, I can see you mean it."
            # talk:30984001:"Consider it water under the bridge."
            # talk:30984002:"A momentary lapse of judgment. "All's well", as you know."
            assert t309003100_x87(text1=30984000, mode3=1)
    """State 5"""
    return 0

def t309003100_x46(val7=10, z8=12):
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6000:"Talk"
        call = t309003100_x56(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                              flag4=6000)
        if call.Done():
            break
        elif GetEventFlag(1037542701) and not GetEventFlag(1037542702) and GetDistanceToPlayer() < val7:
            """State 1,2"""
            SetEventFlag(1037542702, FlagState.On)
            """State 4"""
            # talk:30984000:"Okay, I can see you mean it."
            # talk:30984001:"Consider it water under the bridge."
            # talk:30984002:"A momentary lapse of judgment. "All's well", as you know."
            assert t309003100_x87(text1=30984000, mode3=1)
    """State 5"""
    return 0

def t309003100_x47(z13=10, z14=12):
    """State 0,1"""
    # actionbutton:6000:"Talk"
    assert (t309003100_x56(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
            flag4=6000))
    """State 2"""
    return 0

def t309003100_x48(val6=10, z7=12):
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6000:"Talk"
        call = t309003100_x56(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000,
                              flag4=6000)
        if call.Done():
            break
        elif GetEventFlag(31002709) and not GetEventFlag(31002710) and GetDistanceToPlayer() < val6:
            """State 1,2"""
            SetEventFlag(31002710, FlagState.On)
            """State 4"""
            # talk:30984000:"Okay, I can see you mean it."
            # talk:30984001:"Consider it water under the bridge."
            # talk:30984002:"A momentary lapse of judgment. "All's well", as you know."
            assert t309003100_x87(text1=30984000, mode3=1)
    """State 5"""
    return 0

def t309003100_x49():
    """State 0,1"""
    if ((GetEventFlag(3685) or GetEventFlag(3686) or GetEventFlag(3691) or GetEventFlag(3692) or GetEventFlag(3694))
        and not GetEventFlag(31002711) and not GetEventFlag(31002710)):
        """State 2,5"""
        SetEventFlag(31002711, FlagState.On)
        """State 9"""
        Label('L0')
        # talk:30980600:"Last chance to surrender, mate."
        # talk:30980601:"Grovel...and I'll forgive you."
        def ExitPause():
            SetEventFlagIf(GetEventFlag(31002711), 31009218, FlagState.On)
            SetEventFlagIf(GetEventFlag(1037422733), 1038419267, FlagState.On)
            SetEventFlagIf(GetEventFlag(1037542703), 1037549213, FlagState.On)
        assert (t309003100_x87(text1=30980600, mode3=1) and (CheckSpecificPersonTalkHasEnded(2) or GetEventFlag(31002709)
                or GetEventFlag(1037422731) or GetEventFlag(1037542701)))
    elif GetEventFlag(3687) and not GetEventFlag(1037422733) and not GetEventFlag(1037422732):
        """State 3,6"""
        SetEventFlag(1037422733, FlagState.On)
        Goto('L0')
    elif (GetEventFlag(3688) or GetEventFlag(3693)) and not GetEventFlag(1037542703) and not GetEventFlag(1037542702):
        """State 4,7"""
        SetEventFlag(1037542703, FlagState.On)
        Goto('L0')
    else:
        """State 8"""
        pass
    """State 10"""
    return 0

def t309003100_x50():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90300, -1)
    assert t309003100_x7()
    """State 2"""
    return 0

def t309003100_x51():
    """State 0,1"""
    if not GetEventFlag(31009275):
        """State 2,11"""
        # talk:30919000:"Well, finally made it, eh, and just in time."
        # talk:30919001:"For the grand reopening of Patches' Emporium."
        # talk:30919002:"Where you won't need a refund, 'cause everything is top notch!"
        assert t309003100_x86(text2=30919000, mode4=1)
        """State 7"""
        SetEventFlag(31009275, FlagState.On)
        """State 9"""
        Label('L0')
        SetEventFlag(31009266, FlagState.Off)
        """State 10"""
        Label('L1')
        SetEventFlag(31002708, FlagState.On)
    elif GetEventFlag(31002710) and not GetEventFlag(31002712):
        """State 3,12"""
        # talk:30984100:"So. Do you need something from me?"
        assert t309003100_x86(text2=30984100, mode4=1)
        """State 8"""
        SetEventFlag(31002712, FlagState.On)
        Goto('L0')
    elif not GetEventFlag(31002708) and GetEventFlag(31009266):
        """State 4,13"""
        # talk:30983000:"Well, it looks like you've seen the error of your ways."
        # talk:30983001:"..."
        # talk:30983002:"Water under the bridge. Am I wrong?"
        # talk:30983003:"We'll call it a momentary lapse of judgment. "All's well", as you know."
        # talk:30983004:"So, what can I do you for today?"
        assert t309003100_x86(text2=30983000, mode4=1)
        Goto('L0')
    elif not GetEventFlag(31002708):
        """State 5,14"""
        # talk:30919100:"Hello, again. Welcome to Patches' Emporium."
        assert t309003100_x86(text2=30919100, mode4=1)
        Goto('L1')
    else:
        """State 6,15"""
        # talk:30919400:"Forgot something on your shopping list?"
        # talk:30919401:"No trouble to me."
        assert t309003100_x86(text2=30919400, mode4=1)
    """State 16"""
    return 0

def t309003100_x52():
    """State 0,1"""
    def WhilePaused():
        RequestAnimation(90305, -1)
    assert t309003100_x23()
    """State 2"""
    return 0

def t309003100_x53():
    """State 0,1"""
    if not GetEventFlag(60816):
        """State 2,4"""
        SetEventFlag(60816, FlagState.On)
        """State 5"""
        # gesture:25:Calm Down!
        AcquireGesture(25)
    else:
        """State 3"""
        pass
    """State 6"""
    return 0

def t309003100_x54():
    """State 0,1"""
    if not GetEventFlag(60819):
        """State 2,5"""
        SetEventFlag(60819, FlagState.On)
        """State 4"""
        # gesture:41:Grovel For Mercy
        AcquireGesture(41)
        assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    else:
        """State 3"""
        pass
    """State 6"""
    return 0

def t309003100_x55():
    """State 0,1"""
    if not GetEventFlag(60832):
        """State 2,5"""
        SetEventFlag(60832, FlagState.On)
        """State 4"""
        # gesture:90:Patches' Crouch
        AcquireGesture(90)
        assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    else:
        """State 3"""
        pass
    """State 6"""
    return 0

def t309003100_x56(actionbutton1=6000, flag5=6001, flag10=6000, flag11=6000, flag12=6000, flag13=6000, flag4=6000):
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
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t309003100_x57():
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

def t309003100_x58():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t309003100_x59(lot1=_):
    """State 0,1"""
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t309003100_x60(val2=_, val3=_):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t309003100_x76()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t309003100_x57()
    else:
        """State 4,7"""
        call = t309003100_x89()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t309003100_x57()
    """State 9"""
    return 0

def t309003100_x61():
    """State 0,1"""
    assert t309003100_x57()
    """State 2"""
    return 0

def t309003100_x62(flag1=3683, flag2=3681, flag3=3682, val1=5, val2=_, val3=_, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t309003100_x79(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t309003100_x78()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t309003100_x63(val1=5, val2=_, val3=_, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t309003100_x66(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t309003100_x70(val1=val1, z1=z1)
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
            call = t309003100_x72(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t309003100_x83() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t309003100_x68(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t309003100_x64(val2=_, val3=_):
    """State 0,1"""
    call = t309003100_x74(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t309003100_x60(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t309003100_x65(flag1=3683, val2=_, val3=_):
    """State 0,8"""
    assert t309003100_x91()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t309003100_x77()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t309003100_x57()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t309003100_x66(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t309003100_x67(machine1=2000, val12=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t309003100_x56(actionbutton1=actionbutton1, flag5=flag5, flag10=6000, flag11=6000, flag12=6000,
                flag13=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t309003100_x67(machine1=_, val12=_):
    """State 0,1"""
    if MachineExists(machine1):
        """State 2"""
        assert GetCurrentStateElapsedFrames() > 1
        """State 4"""
        def WhilePaused():
            RunMachine(machine1)
        assert GetMachineResult() == val12
        """State 5"""
        return 0
    else:
        """State 3,6"""
        return 1

def t309003100_x68(val2=_, val3=_):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t309003100_x57()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t309003100_x69()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t309003100_x84()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t309003100_x69():
    """State 0,1"""
    assert t309003100_x67(machine1=1101, val12=1101)
    """State 2"""
    return 0

def t309003100_x70(val1=5, z1=1):
    """State 0,2"""
    assert t309003100_x80()
    """State 1"""
    call = t309003100_x71()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t309003100_x82()
    """State 4"""
    return 0

def t309003100_x71():
    """State 0,1"""
    assert t309003100_x67(machine1=1000, val12=1000)
    """State 2"""
    return 0

def t309003100_x72(val5=12):
    """State 0,1"""
    call = t309003100_x73()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t309003100_x83()
    """State 3"""
    return 0

def t309003100_x73():
    """State 0,1"""
    assert t309003100_x67(machine1=1100, val12=1100)
    """State 2"""
    return 0

def t309003100_x74(val2=_, val3=_):
    """State 0,5"""
    assert t309003100_x91()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t309003100_x75()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t309003100_x85()
    """Unused"""
    """State 6"""
    return 0

def t309003100_x75():
    """State 0,2"""
    call = t309003100_x67(machine1=1102, val12=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t309003100_x76():
    """State 0,1"""
    assert t309003100_x67(machine1=1001, val12=1001)
    """State 2"""
    return 0

def t309003100_x77():
    """State 0,1"""
    assert t309003100_x67(machine1=1103, val12=1103)
    """State 2"""
    return 0

def t309003100_x78():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t309003100_x79(flag1=3683, flag2=3681, flag3=3682, val1=5, val2=_, val3=_, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t309003100_x63(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t309003100_x65(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t309003100_x64(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t309003100_x90() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t309003100_x80():
    """State 0,1"""
    assert t309003100_x81()
    """State 2"""
    return 0

def t309003100_x81():
    """State 0,1"""
    assert t309003100_x67(machine1=1104, val12=1104)
    """State 2"""
    return 0

def t309003100_x82():
    """State 0,1"""
    call = t309003100_x67(machine1=1201, val12=1201)
    if call.Get() == 1:
        """State 2"""
        assert t309003100_x61()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t309003100_x83():
    """State 0,1"""
    call = t309003100_x67(machine1=1300, val12=1300)
    if call.Get() == 1:
        """State 2"""
        assert t309003100_x61()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t309003100_x84():
    """State 0,1"""
    call = t309003100_x67(machine1=1301, val12=1301)
    if call.Get() == 1:
        """State 2"""
        assert t309003100_x61()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t309003100_x85():
    """State 0,1"""
    call = t309003100_x67(machine1=1302, val12=1302)
    if call.Get() == 1:
        """State 2"""
        assert t309003100_x61()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t309003100_x86(text2=_, mode4=1):
    """State 0,4"""
    assert t309003100_x58() and CheckSpecificPersonTalkHasEnded(0)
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

def t309003100_x87(text1=_, mode3=1):
    """State 0,4"""
    assert t309003100_x88() and CheckSpecificPersonTalkHasEnded(0)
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

def t309003100_x88():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t309003100_x89():
    """State 0,1"""
    assert t309003100_x67(machine1=1002, val12=1002)
    """State 2"""
    return 0

def t309003100_x90():
    """State 0,1"""
    assert t309003100_x57()
    """State 2"""
    return 0

def t309003100_x91():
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

