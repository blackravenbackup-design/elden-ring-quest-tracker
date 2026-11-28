# -*- coding: utf-8 -*-
def t106016000_1():
    """State 0,1"""
    # actionbutton:6000:"Talk"
    t106016000_x40(flag1=3743, flag2=3741, flag3=3742, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1)
    Quit()

def t106016000_1000():
    """State 0,2,3"""
    assert t106016000_x0()
    """State 1"""
    EndMachine(1000)
    Quit()

def t106016000_1101():
    """State 0,2,3"""
    assert t106016000_x1()
    """State 1"""
    EndMachine(1101)
    Quit()

def t106016000_1102():
    """State 0,2,3"""
    t106016000_x2()
    Quit()
    """Unused"""
    """State 1"""
    EndMachine(1102)
    Quit()

def t106016000_2000():
    """State 0,2,3"""
    assert t106016000_x3()
    """State 1"""
    EndMachine(2000)
    Quit()

def t106016000_x0():
    """State 0,2"""
    if GetEventFlag(3747):
        """State 3"""
        def WhilePaused():
            RequestAnimation(20000, -1)
            SetLookAtEntityForTalk(-1, 10000)
        assert t106016000_x9()
    elif GetEventFlag(3748):
        """State 4"""
        assert t106016000_x31()
    else:
        """State 1"""
        pass
    """State 5"""
    return 0

def t106016000_x1():
    """State 0,1,2"""
    SetEventFlag(1034502745, FlagState.On)
    """State 3"""
    RequestAnimation(20008, -1)
    assert t106016000_x5(flag9=1034502740, flag10=1034502741)
    """State 4"""
    return 0

def t106016000_x2():
    """State 0,1"""
    assert not GetEventFlag(1034509403) and not GetEventFlag(1034502743)
    """State 3"""
    SetEventFlag(1034502742, FlagState.On)
    # talk:10630020:"To think such was thy plot."
    # talk:10630021:"Well, I refuse to indulge thy fantasies."
    # talk:10630022:"I relinquished a natural death long, long ago."
    def WhilePaused():
        RequestAnimation(20000, -1)
    def ExitPause():
        SetEventFlag(1034502742, FlagState.Off)
    assert t106016000_x66(text1=10630020, flag9=1034509403, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    def WhilePaused():
        RequestAnimation(20000, -1)
    Quit()
    """Unused"""
    """State 4"""
    return 0

def t106016000_x3():
    """State 0"""
    while Loop('mainloop'):
        """State 2"""
        Label('L0')
        SetEventFlag(1034509422, FlagState.Off)
        while True:
            """State 1"""
            if GetEventFlag(3747):
                """State 6"""
                call = t106016000_x4()
                if call.Done():
                    break
                elif not GetEventFlag(3747):
                    pass
            elif GetEventFlag(3748):
                """State 9"""
                call = t106016000_x32()
                if call.Done():
                    """State 3"""
                    if GetEventFlag(1034509422):
                        """State 7"""
                        call = t106016000_x30()
                        if call.Get() == 0:
                            break
                        elif call.Done():
                            Continue('mainloop')
                        elif GetDistanceToPlayer() > 5:
                            Break('mainloop')
                    else:
                        """State 4"""
                        # goods:8159:Fingerslayer Blade
                        if (ComparePlayerInventoryNumber(ItemType.Goods, 8159, CompareType.GreaterOrEqual, 1, False)
                            or GetEventFlag(1034509420)):
                            """State 5"""
                            SetEventFlag(1034502745, FlagState.On)
                            break
                        else:
                            break
                elif not GetEventFlag(3748):
                    pass
        """State 10"""
        return 0
    """State 8"""
    assert t106016000_x35()
    Goto('L0')

def t106016000_x4():
    """State 0,1"""
    if GetEventFlag(1034509432) and not GetEventFlag(1034509409):
        """State 3"""
        # actionbutton:6413:"Where did the body go?"
        assert (t106016000_x34(actionbutton1=6413, flag5=6001, flag12=6000, flag13=6000, flag14=6000, flag15=6000,
                flag4=6000))
    else:
        """State 2"""
        # actionbutton:6000:"Talk"
        assert (t106016000_x34(actionbutton1=6000, flag5=6001, flag12=6000, flag13=6000, flag14=6000, flag15=6000,
                flag4=6000))
    """State 4"""
    return 0

def t106016000_x5(flag9=1034502740, flag10=1034502741):
    """State 0,1"""
    if not GetEventFlag(flag9):
        """State 3"""
        # talk:10630000:"What hopest thou to profit?"
        assert t106016000_x66(text1=10630000, flag9=flag9, mode3=1)
    elif not GetEventFlag(flag10):
        """State 4"""
        # talk:10630010:"..."
        assert t106016000_x66(text1=10630010, flag9=flag10, mode3=1)
    else:
        """State 2"""
        pass
    """State 5"""
    return 0

def t106016000_x6():
    """State 0,1"""
    if GetEventFlag(1034509405):
        """State 2"""
        Label('L0')
        """State 5"""
        assert t106016000_x7()
    elif GetEventFlag(1034509431):
        """State 4"""
        Label('L1')
        """State 6"""
        assert t106016000_x15()
    else:
        """State 3"""
        if GetEventFlag(11109506):
            Goto('L0')
        else:
            Goto('L1')
    """State 7"""
    return 0

def t106016000_x7():
    """State 0,1"""
    if GetEventFlag(1034509432):
        """State 3"""
        assert t106016000_x13()
    else:
        """State 2"""
        assert t106016000_x12()
    """State 4"""
    return 0

def t106016000_x8():
    """State 0,1"""
    if GetEventFlag(1042369405):
        """State 8"""
        # talk:10610100:"Oh, again we cross paths."
        # talk:10610101:"I believe I said my name was Renna, when last we met."
        # talk:10610102:"It pleaseth me to see Torrent hale and hearty..."
        # talk:10610103:"But Tarnished, what business hast thou here?"
        # talk:10610104:"I have no memory of inking thee an invitation."
        assert t106016000_x65(text2=10610100, mode4=1)
    else:
        """State 9"""
        # talk:10610200:"Mm? a Tarnished, here?"
        # talk:10610201:"Thou must have some business in mind, to come all this way."
        # talk:10610202:"Though I have no memory of inking thee an invitation."
        assert t106016000_x65(text2=10610200, mode4=1)
    """State 2"""
    ClearPreviousMenuSelection()
    """State 3"""
    ClearTalkListData()
    """State 4"""
    # action:21061006:"No particular reason"
    AddTalkListData(1, 21061006, -1)
    """State 5"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 6"""
    if GetTalkListEntryResult() == 1:
        """State 7"""
        if GetEventFlag(1042369406):
            """State 10"""
            # talk:10612000:"No reason in particular, thou claimest?"
            # talk:10612001:"Intriguing. Then mayhaps fate hath steered thee to this reunion."
            # talk:10612002:"..."
            # talk:10612003:"Wilt thou enter into my service?"
            # talk:10612004:"I am the witch Ranni. I stole Death long ago, and search now for the dark path."
            # talk:10612005:"That I might one day upend the whole of it, and rid the world of all that came before."
            # talk:10612006:"Well? Has that roused thy interest?"
            assert t106016000_x65(text2=10612000, mode4=1)
        else:
            """State 12"""
            # talk:10612050:"No reason in particular, thou claimest?"
            # talk:10612051:"Intriguing. Then mayhaps fate hath steered thee to this encounter."
            # talk:10612052:"..."
            # talk:10612053:"Wilt thou enter into my service?"
            # talk:10612054:"I am the witch Ranni. I stole Death long ago, and search now for the dark path."
            # talk:10612055:"That I might one day upend the whole of it, and rid the world of all that came before."
            # talk:10612056:"Well? Has that roused thy interest?"
            assert t106016000_x65(text2=10612050, mode4=1)
        """State 11"""
        assert t106016000_x14()
    else:
        pass
    """State 13"""
    return 0

def t106016000_x9():
    """State 0,1"""
    if GetEventFlag(1034509410):
        """State 2"""
        if GetEventFlag(1034509417):
            """State 5"""
            assert t106016000_x11()
        else:
            """State 4"""
            assert t106016000_x10()
    else:
        """State 3"""
        assert t106016000_x6()
    """State 6"""
    return 0

def t106016000_x10():
    """State 0,1"""
    if GetEventFlag(1034509412):
        """State 2"""
        assert t106016000_x17()
    else:
        """State 3"""
        assert t106016000_x18()
    """State 4"""
    return 0

def t106016000_x11():
    """State 0,1"""
    if GetEventFlag(1034509416):
        """State 3"""
        # talk:10614100:"I shall soon enter my slumber."
        # talk:10614101:"And it will be some time before I wake."
        # talk:10614102:"I have high hopes for thee."
        # talk:10614103:"I look forward to the good news when I arise."
        assert t106016000_x65(text2=10614100, mode4=1)
    else:
        """State 2"""
        # talk:10614000:"Ah, allow me to forewarn thee."
        # talk:10614001:"I shall soon enter my slumber."
        # talk:10614002:"And it will be some time before I wake."
        # talk:10614003:"This doll's body is not without its hindrances..."
        # talk:10614004:"Still, I have high hopes for thee."
        # talk:10614005:"I look forward to the good news when I arise."
        assert t106016000_x64(text3=10614000, flag11=1034509416, mode5=1)
    """State 4"""
    return 0

def t106016000_x12():
    """State 0,1"""
    if GetEventFlag(1042369405):
        """State 8"""
        # talk:10610100:"Oh, again we cross paths."
        # talk:10610101:"I believe I said my name was Renna, when last we met."
        # talk:10610102:"It pleaseth me to see Torrent hale and hearty..."
        # talk:10610103:"But Tarnished, what business hast thou here?"
        # talk:10610104:"I have no memory of inking thee an invitation."
        assert t106016000_x65(text2=10610100, mode4=1)
    else:
        """State 9"""
        # talk:10610200:"Mm? a Tarnished, here?"
        # talk:10610201:"Thou must have some business in mind, to come all this way."
        # talk:10610202:"Though I have no memory of inking thee an invitation."
        assert t106016000_x65(text2=10610200, mode4=1)
    """State 2"""
    ClearPreviousMenuSelection()
    """State 5"""
    ClearTalkListData()
    """State 3"""
    # action:21061004:"You must be Ranni the Witch, behind the Night of the Black Knives"
    AddTalkListData(1, 21061004, -1)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 7"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 4"""
    if GetTalkListEntryResult() == 1:
        """State 10"""
        # talk:10611000:"I see. Quite the sleuth, aren't we."
        # talk:10611001:"Indeed, I am the witch Ranni."
        # talk:10611002:"I stole a fragment of the Rune of Death, and used it to forge the godslaying black knives through fearsome rite."
        # talk:10611003:"I did it all."
        # talk:10611004:"But sadly for thee, the cursemark thou seekest is not to be found here."
        # talk:10611005:"I have slain the body I was born into, and cast it away."
        # talk:10611006:"And it is upon that flesh the cursemark is carved."
        assert t106016000_x64(text3=10611000, flag11=1034509432, mode5=1)
        """State 6"""
        SetEventFlag(1034509405, FlagState.On)
    else:
        pass
    """State 11"""
    return 0

def t106016000_x13():
    """State 0,1"""
    if not GetEventFlag(1034509409):
        """State 8"""
        # talk:10611100:"And why should I reveal that to thee?"
        # talk:10611101:"I performed the act not to bury the past, nor in shame of the deed,"
        # talk:10611102:"but all the same, thy begging compels me not a jot."
        # talk:10611103:"The cursemark thou seekest is not here. That is all I will say."
        # talk:10611104:"Now, begone."
        assert t106016000_x64(text3=10611100, flag11=1034509409, mode5=1)
    else:
        """State 9"""
        # talk:10611200:"The cursemark thou seekest is not here. That is all I will say."
        # talk:10611201:"Now, begone."
        assert t106016000_x65(text2=10611200, mode4=1)
    """State 2"""
    if GetEventFlag(11109518):
        """State 3"""
        ClearPreviousMenuSelection()
        """State 4"""
        ClearTalkListData()
        """State 5"""
        # action:21061005:"I wish to serve you"
        AddTalkListData(1, 21061005, -1)
        """State 6"""
        OpenConversationChoicesMenu(0)
        assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
        """State 7"""
        if GetTalkListEntryResult() == 1:
            """State 10"""
            # talk:10611300:"Oh, is that so?"
            # talk:10611301:"Thou wouldst render me aid, is that thy proposal?"
            # talk:10611302:"Affording thyself opportunity to grope about for the cursemark's location, no doubt?"
            # talk:10611303:"..."
            # talk:10611304:"Very well..."
            # talk:10611305:"There's nothing wrong with a well-laid scheme."
            # talk:10611306:"What's more, if my past and past wounds beckon to thee,"
            # talk:10611307:"I am curious enough to see what thy destiny portends..."
            # talk:10611308:"I'll allow it. Enter my service."
            # talk:10611309:"And good hunting to thee."
            assert t106016000_x64(text3=10611300, flag11=1034509410, mode5=1)
        else:
            pass
    else:
        pass
    """State 11"""
    return 0

def t106016000_x14():
    """State 0,1"""
    ClearPreviousMenuSelection()
    """State 2"""
    ClearTalkListData()
    """State 3"""
    # action:21061007:"Serve Ranni the Witch"
    AddTalkListData(1, 21061007, -1)
    # action:21061008:"Do not serve"
    AddTalkListData(2, 21061008, -1)
    """State 4"""
    OpenConversationChoicesMenu(0)
    assert not (CheckSpecificPersonMenuIsOpen(12, 0) and not CheckSpecificPersonGenericDialogIsOpen(0))
    """State 5"""
    if GetTalkListEntryResult() == 1:
        """State 7"""
        # talk:10612100:"I see. A choice well made."
        # talk:10612101:"Thou'rt a rare sort. Not many would have accepted the offer."
        # talk:10612102:"But I require as much of those under my command."
        # talk:10612103:"I anticipate good work from thee."
        assert t106016000_x64(text3=10612100, flag11=1034509410, mode5=1)
        """State 6"""
        Label('L0')
        SetEventFlag(1034509431, FlagState.On)
    elif GetTalkListEntryResult() == 2:
        """State 8"""
        # talk:10612200:"I see. More's the pity."
        # talk:10612201:"Come to me again, shouldst thou change thy heart."
        # talk:10612202:"Surrendering thyself into the service of a doll-witch..."
        # talk:10612203:"Is not as frightful as thou fearest..."
        assert t106016000_x64(text3=10612200, flag11=1034509411, mode5=1)
        Goto('L0')
    else:
        pass
    """State 9"""
    return 0

def t106016000_x15():
    """State 0,1"""
    if GetEventFlag(1034509411):
        """State 3"""
        assert t106016000_x16()
    else:
        """State 2"""
        assert t106016000_x8()
    """State 4"""
    return 0

def t106016000_x16():
    """State 0,1"""
    # talk:10612300:"Ah, art thou persuaded to my cause?"
    # talk:10612301:"Then, again I shall ask, wilt thou enter into my service?"
    assert t106016000_x65(text2=10612300, mode4=1)
    """State 2"""
    assert t106016000_x14()
    """State 3"""
    return 0

def t106016000_x17():
    """State 0,1"""
    if GetEventFlag(1034509413):
        """State 2"""
        if GetEventFlag(1034509437):
            """State 6"""
            # talk:10613700:"Speak with the three who await thee below."
            # talk:10613701:"Thou needst not indulge them unduly, but they too wish to appraise thy worth."
            # talk:10613702:"It hath been a passing long time since a newcomer entered my service, after all."
            assert t106016000_x65(text2=10613700, mode4=1)
        else:
            """State 5"""
            # talk:10613100:"Speak with the three who await thee below."
            # talk:10613101:"Thou needst not indulge them unduly, but they too wish to appraise thy worth."
            # talk:10613102:"It hath been a passing long time since a newcomer entered my service, after all."
            assert t106016000_x65(text2=10613100, mode4=1)
    else:
        """State 4"""
        # talk:10613000:"Good, then I ask we proceed with haste."
        # talk:10613001:"There is, in my service, a half-wolven warrior by the name of Blaidd."
        # talk:10613002:"I would have thee join him in searching for the hidden treasure of Nokron, the Eternal City."
        # talk:10613003:"I have called for Blaidd to greet thee below. Take from him the particulars."
        # talk:10613004:"Ah, and there wilt thou find Iji, my war counselor, and Seluvis, preceptor in the sorcerous arts, also."
        # talk:10613005:"Heed not their peculiarities; feel secure in gaining from them what advantage thou canst."
        # talk:10613006:"I am sure the others will be doing just the same."
        assert t106016000_x64(text3=10613000, flag11=1034509413, mode5=1)
        """State 3"""
        SetEventFlag(1034509418, FlagState.On)
    """State 7"""
    return 0

def t106016000_x18():
    """State 0,1"""
    if GetEventFlag(1034509415):
        """State 4"""
        # talk:10613600:"Ah, yes. Iji, my war counselor, and Seluvis, preceptor in the sorcerous arts, can be found below."
        # talk:10613601:"Like thee, they are in my service."
        # talk:10613602:"Heed not their peculiarities; feel secure in gaining from them what advantage thou canst."
        # talk:10613603:"I am sure the others will be doing just the same."
        assert t106016000_x65(text2=10613600, mode4=1)
        """State 2"""
        SetEventFlag(1034509418, FlagState.On)
    else:
        """State 3"""
        # talk:10613500:"Good, then I ask we proceed with haste."
        # talk:10613501:"Art thou aware of the star that struck Limgrave?"
        # talk:10613502:"It left a vast crater, and through it lieth the Eternal City of Nokron."
        # talk:10613503:"Go there to find the city's hidden treasure."
        assert t106016000_x64(text3=10613500, flag11=1034509415, mode5=1)
    """State 5"""
    return 0

def t106016000_x19():
    """State 0,1"""
    if GetEventFlag(1034509422):
        """State 3"""
        assert t106016000_x22()
    else:
        """State 2"""
        if GetEventFlag(1034509425):
            """State 4"""
            assert t106016000_x26()
        else:
            """State 5"""
            assert t106016000_x27()
    """State 6"""
    return 0

def t106016000_x20(actionbutton2=6000, flag16=6001, flag17=6000, flag18=6000, flag19=6000, flag20=6000, flag21=6000,
                   actionbutton3=_):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag16) or GetEventFlag(flag17) or GetEventFlag(flag18) or GetEventFlag(flag19) or
                GetEventFlag(flag20))
        """State 4"""
        assert not GetEventFlag(flag21)
        """State 2"""
        if (GetEventFlag(flag21) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag16) and not GetEventFlag(flag17) and not GetEventFlag(flag18)
            and not GetEventFlag(flag19) and not GetEventFlag(flag20))):
            pass
        # actionbutton:6000:"Talk"
        elif CheckActionButtonArea(actionbutton2):
            """State 5"""
            return 0
        elif CheckActionButtonArea(actionbutton3):
            break
    """State 6"""
    return 1

def t106016000_x21():
    """State 0"""
    while True:
        """State 3"""
        # actionbutton:6000:"Talk"
        # actionbutton:6411:"Administer draught"
        call = t106016000_x20(actionbutton2=6000, flag16=6001, flag17=6000, flag18=6000, flag19=6000, flag20=6000,
                              flag21=6000, actionbutton3=6411)
        if call.Get() == 1:
            """State 1"""
            Label('L0')
            SetEventFlag(1034509422, FlagState.On)
        elif call.Done():
            break
        elif GetEventFlag(1034509423):
            """State 4"""
            # actionbutton:6000:"Talk"
            # actionbutton:6412:"Administer draught"
            call = t106016000_x20(actionbutton2=6000, flag16=6001, flag17=6000, flag18=6000, flag19=6000, flag20=6000,
                                  flag21=6000, actionbutton3=6412)
            if call.Get() == 1:
                Goto('L0')
            elif call.Done():
                break
            elif not GetEventFlag(1034509423):
                continue
        """State 5"""
        Label('L1')
        return 0
    """State 2"""
    SetEventFlag(1034509423, FlagState.On)
    Goto('L1')

def t106016000_x22():
    """State 0,1"""
    assert t106016000_x23()
    """State 2"""
    return 0

def t106016000_x23():
    """State 0,1"""
    # talk:10626000:"Well, this is a most unpleasant awakening."
    # talk:10626001:"The depths of wickedness never fail to surprise me."
    # talk:10626002:"I am saddened. That thou wouldst succumb to such depravity."
    # talk:10626003:"Led astray by Seluvis, with devious tonic in hand,"
    # talk:10626004:"Didst thou think to have thy way with me?"
    # talk:10626005:"Be gone. Hapless scum."
    # talk:10626006:"I won't have another whiff of thy rotten breath."
    assert t106016000_x64(text3=10626000, flag11=1034509426, mode5=1)
    """State 2"""
    return 0

def t106016000_x24():
    """State 0,1"""
    # talk:10626100:"I have spoken. Away from my sight."
    assert t106016000_x64(text3=10626100, flag11=1034509427, mode5=1)
    """State 2"""
    return 0

def t106016000_x25():
    """State 0,1"""
    GiveSpEffectToSelf(9649)
    GiveSpEffectToPlayer(9711)
    # talk:10626200:"This is the third time, fiend."
    # talk:10626201:"Enough of thy unbearable breath."
    def WhilePaused():
        GiveSpEffectToSelf(9649)
    def ExitPause():
        GiveSpEffectToSelf(9649)
    assert t106016000_x66(text1=10626200, flag9=1034509428, mode3=1) and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    return 0

def t106016000_x26():
    """State 0,1"""
    if not GetEventFlag(1034509426):
        """State 3"""
        assert t106016000_x23()
    else:
        """State 2"""
        if not GetEventFlag(1034509427):
            """State 4"""
            assert t106016000_x24()
        else:
            """State 5"""
            assert t106016000_x25()
    """State 6"""
    return 0

def t106016000_x27():
    """State 0,7"""
    # goods:8159:Fingerslayer Blade
    if ComparePlayerInventoryNumber(ItemType.Goods, 8159, CompareType.GreaterOrEqual, 1, False) or GetEventFlag(1034509420):
        """State 1"""
        if GetEventFlag(1034509420):
            """State 2"""
            if GetEventFlag(1034509405):
                """State 4"""
                if GetEventFlag(1034509421):
                    """State 11"""
                    # talk:10617200:"What is it?"
                    # talk:10617201:"Thy purpose in approaching me was to obtain the cursemark, was it not?"
                    # talk:10617202:"You may leave now."
                    # talk:10617203:"I, too, am to depart on a journey. Upon the dark path only I may tread."
                    assert t106016000_x65(text2=10617200, mode4=1)
                else:
                    """State 9"""
                    assert t106016000_x28()
            else:
                """State 5"""
                if GetEventFlag(1034509421):
                    """State 12"""
                    # talk:10617600:"What is it? You may go."
                    # talk:10617601:"I, too, am to depart on a journey. Upon the dark path only I may tread."
                    assert t106016000_x65(text2=10617600, mode4=1)
                else:
                    """State 10"""
                    assert t106016000_x29()
        else:
            """State 8"""
            # talk:10617000:"Ahh...It was thee."
            # talk:10617001:"Not Blaidd, it seemeth."
            # talk:10617002:"Even in my slumber, I sensed it."
            # talk:10617003:"It is in thy possession, is it not? The hidden treasure of Nokron?"
            # talk:10617004:"My thanks. Finally, all the pieces are in place."
            # talk:10617005:"Soon must I begin my journey. Upon the dark path only I may tread."
            assert t106016000_x64(text3=10617000, flag11=1034509420, mode5=1)
            """State 3"""
            SetEventFlag(1034509429, FlagState.On)
            """State 6"""
            # goods:8159:Fingerslayer Blade
            PlayerEquipmentQuantityChange(ItemType.Goods, 8159, -1)
    else:
        """State 13"""
        # talk:10614100:"I shall soon enter my slumber."
        # talk:10614101:"And it will be some time before I wake."
        # talk:10614102:"I have high hopes for thee."
        # talk:10614103:"I look forward to the good news when I arise."
        assert t106016000_x65(text2=10614100, mode4=1)
    """State 14"""
    return 0

def t106016000_x28():
    """State 0,1"""
    # talk:10617100:"Ah, but before I leave, I must entrust thee with this."
    # talk:10617101:"Take it."
    assert t106016000_x64(text3=10617100, flag11=1034509421, mode5=1)
    """State 2"""
    # lot:103910:Carian Inverted Statue
    assert t106016000_x37(lot1=103910)
    """State 3"""
    # talk:10617110:"My discarded flesh lieth beyond the seal unlocked by it."
    # talk:10617111:"Upon which is carved the cursemark of thy desire."
    # talk:10617112:"I can fathom what thy purpose might be."
    # talk:10617113:"Neither of us is welcomed by the brighter path, I see."
    # talk:10617114:"You may leave now."
    # talk:10617115:"It was but brief, but thou gavest me fine service."
    assert t106016000_x65(text2=10617110, mode4=1)
    """State 4"""
    return 0

def t106016000_x29():
    """State 0,2"""
    # talk:10617500:"Ah, but before I leave, I shall entrust thee with this."
    assert t106016000_x64(text3=10617500, flag11=1034509421, mode5=1)
    """State 3"""
    # lot:103910:Carian Inverted Statue
    assert t106016000_x37(lot1=103910)
    """State 1"""
    if GetEventFlag(1042369406):
        """State 4"""
        # talk:10617510:"My thanks, for thy sterling efforts."
        # talk:10617511:"A strange gift, perhaps, but a rare sort such as thee would welcome it, I am sure."
        # talk:10617512:"I am certain now, fate steered us to our reunion."
        # talk:10617513:"I must thank Torrent too, for his part."
        # talk:10617514:"You may leave now."
        # talk:10617515:"It was but brief, but thou gavest me fine service."
        assert t106016000_x65(text2=10617510, mode4=1)
    else:
        """State 5"""
        # talk:10617520:"My thanks, for thy sterling efforts."
        # talk:10617521:"A strange gift, perhaps, but a rare sort such as thee would welcome it, I am sure."
        # talk:10617522:"I am certain now, fate steered us to our first encounter."
        # talk:10617523:"I must thank Torrent too, for his part."
        # talk:10617524:"You may leave now."
        # talk:10617525:"It was but brief, but thou gavest me fine service."
        assert t106016000_x65(text2=10617520, mode4=1)
    """State 6"""
    return 0

def t106016000_x30():
    """State 0,5"""
    # action:21061009:"Administer Amber Draught?"
    call = t106016000_x33(action1=21061009)
    if call.Get() == 0:
        """State 1"""
        SetEventFlag(1034509424, FlagState.On)
        SetEventFlag(1034509425, FlagState.On)
        """State 4"""
        SetEventFlag(1034502745, FlagState.On)
        """State 3"""
        # goods:8166:Amber Draught
        PlayerEquipmentQuantityChange(ItemType.Goods, 8166, -1)
        """State 6"""
        return 0
    elif call.Done():
        """State 2"""
        SetEventFlag(1034509423, FlagState.On)
        """State 7"""
        return 1

def t106016000_x31():
    """State 0,1"""
    if not GetEventFlag(1034502745) and not GetEventFlag(1034509429):
        """State 3"""
        # talk:10614500:"..."
        assert t106016000_x65(text2=10614500, mode4=1)
    else:
        """State 2"""
        def WhilePaused():
            RequestAnimation(20000, -1)
        assert t106016000_x19()
    """State 4"""
    return 0

def t106016000_x32():
    """State 0"""
    while True:
        """State 1"""
        # actionbutton:6000:"Talk"
        call = t106016000_x34(actionbutton1=6000, flag5=6001, flag12=6000, flag13=6000, flag14=6000, flag15=6000,
                              flag4=6000)
        if call.Done():
            break
        # goods:8166:Amber Draught
        elif (not GetEventFlag(1034509424) and ComparePlayerInventoryNumber(ItemType.Goods, 8166, CompareType.GreaterOrEqual,
              1, False) and not GetEventFlag(1034502745)):
            """State 2"""
            call = t106016000_x21()
            if call.Done():
                break
            # goods:8166:Amber Draught
            elif (GetEventFlag(1034509424) or ComparePlayerInventoryNumber(ItemType.Goods, 8166, CompareType.Equal,
                  0, False) or GetEventFlag(1034502745)):
                pass
    """State 3"""
    return 0

def t106016000_x33(action1=21061009):
    """State 0,1"""
    # action:21061009:"Administer Amber Draught?"
    OpenGenericDialog(DialogBoxType.CenterBottom2, action1, DialogResult.Leave, DialogBoxStyle.Unk, 2)
    assert not CheckSpecificPersonGenericDialogIsOpen(0)
    """State 2"""
    if GetGenericDialogButtonResult() == DialogResult.Left:
        """State 3"""
        return 0
    else:
        """State 4"""
        return 1

def t106016000_x34(actionbutton1=_, flag5=6001, flag12=6000, flag13=6000, flag14=6000, flag15=6000, flag4=6000):
    """State 0"""
    while True:
        """State 1"""
        assert not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead() and not IsCharacterDisabled()
        """State 3"""
        assert (GetEventFlag(flag5) or GetEventFlag(flag12) or GetEventFlag(flag13) or GetEventFlag(flag14) or
                GetEventFlag(flag15))
        """State 4"""
        assert not GetEventFlag(flag4)
        """State 2"""
        if (GetEventFlag(flag4) or not (not GetOneLineHelpStatus() and not IsClientPlayer() and not IsPlayerDead()
            and not IsCharacterDisabled()) or (not GetEventFlag(flag5) and not GetEventFlag(flag12) and not GetEventFlag(flag13)
            and not GetEventFlag(flag14) and not GetEventFlag(flag15))):
            pass
        elif CheckActionButtonArea(actionbutton1):
            break
    """State 5"""
    return 0

def t106016000_x35():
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

def t106016000_x36():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ForceCloseGenericDialog()
    ForceCloseMenu()
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t106016000_x37(lot1=103910):
    """State 0,1"""
    # lot:103910:Carian Inverted Statue
    AwardItemLot(lot1)
    assert not IsMenuOpen(MenuType.Bonfire) and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    return 0

def t106016000_x38(val2=10, val3=12):
    """State 0,1"""
    assert GetDistanceToPlayer() < val2 and GetCurrentStateElapsedFrames() > 1
    """State 2"""
    if PlayerDiedFromFallInstantly() == False and PlayerDiedFromFallDamage() == False:
        """State 3,6"""
        call = t106016000_x54()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 5"""
            assert t106016000_x35()
    else:
        """State 4,7"""
        call = t106016000_x68()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 8"""
            assert t106016000_x35()
    """State 9"""
    return 0

def t106016000_x39():
    """State 0,1"""
    assert t106016000_x35()
    """State 2"""
    return 0

def t106016000_x40(flag1=3743, flag2=3741, flag3=3742, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    assert GetCurrentStateElapsedTime() > 1.5
    while True:
        """State 2"""
        call = t106016000_x57(flag1=flag1, flag2=flag2, flag3=flag3, val1=val1, val2=val2, val3=val3, val4=val4,
                              val5=val5, actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7,
                              flag8=flag8, z1=z1, z2=z2, z3=z3, z4=z4, mode1=mode1, mode2=mode2)
        assert IsClientPlayer()
        """State 1"""
        call = t106016000_x56()
        assert not IsClientPlayer()
    """Unused"""
    """State 3"""
    return 0

def t106016000_x41(val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000, flag4=6000, flag5=6001, flag6=6000,
                   flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000, mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 2"""
        call = t106016000_x44(actionbutton1=actionbutton1, flag4=flag4, flag5=flag5, z2=z2, z3=z3, z4=z4)
        def WhilePaused():
            RemoveMyAggroIf(IsAttackedBySomeone() and (DoesSelfHaveSpEffect(9626) and DoesSelfHaveSpEffect(9627)))
            GiveSpEffectToPlayerIf(not CheckSpecificPersonTalkHasEnded(0), 9640)
        if call.Done():
            """State 4"""
            Label('L0')
            ChangeCamera(1000000)
            call = t106016000_x48(val1=val1, z1=z1)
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
            call = t106016000_x50(val5=val5)
            if call.Done():
                continue
            elif IsAttackedBySomeone():
                pass
        elif ((GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6) and not CheckSpecificPersonTalkHasEnded(0)
              and not DoesSelfHaveSpEffect(9625)):
            """State 6"""
            assert t106016000_x61() and CheckSpecificPersonTalkHasEnded(0)
            continue
        elif GetEventFlag(9000):
            """State 1"""
            assert not GetEventFlag(9000)
            continue
        """State 3"""
        def ExitPause():
            RemoveMyAggro()
        assert t106016000_x46(val2=val2, val3=val3)
    """Unused"""
    """State 7"""
    return 0

def t106016000_x42(val2=10, val3=12):
    """State 0,1"""
    call = t106016000_x52(val2=val2, val3=val3)
    assert IsPlayerDead()
    """State 2"""
    t106016000_x38(val2=val2, val3=val3)
    Quit()
    """Unused"""
    """State 3"""
    return 0

def t106016000_x43(flag1=3743, val2=10, val3=12):
    """State 0,8"""
    assert t106016000_x70()
    """State 1"""
    if GetEventFlag(flag1):
        """State 2"""
        pass
    else:
        """State 3"""
        if GetDistanceToPlayer() < val2:
            """State 4,6"""
            call = t106016000_x55()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t106016000_x35()
        else:
            """State 5"""
            pass
    """State 9"""
    return 0

def t106016000_x44(actionbutton1=6000, flag4=6000, flag5=6001, z2=1000000, z3=1000000, z4=1000000):
    """State 0,1"""
    call = t106016000_x45(machine1=2000, val6=2000)
    if call.Get() == 1:
        """State 2"""
        assert (t106016000_x34(actionbutton1=actionbutton1, flag5=flag5, flag12=6000, flag13=6000, flag14=6000,
                flag15=6000, flag4=flag4))
    elif call.Done():
        pass
    """State 3"""
    return 0

def t106016000_x45(machine1=_, val6=_):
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

def t106016000_x46(val2=10, val3=12):
    """State 0"""
    assert GetCurrentStateElapsedFrames() > 1
    """State 5"""
    assert t106016000_x35()
    """State 3"""
    if GetDistanceToPlayer() < val2:
        """State 1"""
        if IsPlayerAttacking():
            """State 6"""
            call = t106016000_x47()
            if call.Done():
                pass
            elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
                """State 7"""
                assert t106016000_x62()
        else:
            """State 4"""
            pass
    else:
        """State 2"""
        pass
    """State 8"""
    return 0

def t106016000_x47():
    """State 0,1"""
    assert t106016000_x45(machine1=1101, val6=1101)
    """State 2"""
    return 0

def t106016000_x48(val1=5, z1=1):
    """State 0,2"""
    assert t106016000_x58()
    """State 1"""
    call = t106016000_x49()
    if call.Done():
        pass
    elif (GetDistanceToPlayer() > val1 or GetTalkInterruptReason() == 6) and not DoesSelfHaveSpEffect(9625):
        """State 3"""
        assert t106016000_x60()
    """State 4"""
    return 0

def t106016000_x49():
    """State 0,1"""
    assert t106016000_x45(machine1=1000, val6=1000)
    """State 2"""
    return 0

def t106016000_x50(val5=12):
    """State 0,1"""
    call = t106016000_x51()
    if call.Done():
        pass
    elif GetDistanceToPlayer() > val5 or GetTalkInterruptReason() == 6:
        """State 2"""
        assert t106016000_x61()
    """State 3"""
    return 0

def t106016000_x51():
    """State 0,1"""
    assert t106016000_x45(machine1=1100, val6=1100)
    """State 2"""
    return 0

def t106016000_x52(val2=10, val3=12):
    """State 0,5"""
    assert t106016000_x70()
    """State 2"""
    assert not GetEventFlag(3000)
    while True:
        """State 1"""
        assert GetDistanceToPlayer() < val2
        """State 3"""
        call = t106016000_x53()
        if call.Done():
            pass
        elif GetDistanceToPlayer() > val3 or GetTalkInterruptReason() == 6:
            """State 4"""
            assert t106016000_x63()
    """Unused"""
    """State 6"""
    return 0

def t106016000_x53():
    """State 0,2"""
    call = t106016000_x45(machine1=1102, val6=1102)
    if call.Get() == 1:
        """State 1"""
        Quit()
    elif call.Done():
        """State 3"""
        return 0

def t106016000_x54():
    """State 0,1"""
    assert t106016000_x45(machine1=1001, val6=1001)
    """State 2"""
    return 0

def t106016000_x55():
    """State 0,1"""
    assert t106016000_x45(machine1=1103, val6=1103)
    """State 2"""
    return 0

def t106016000_x56():
    """State 0"""
    Quit()
    """Unused"""
    """State 1"""
    return 0

def t106016000_x57(flag1=3743, flag2=3741, flag3=3742, val1=5, val2=10, val3=12, val4=10, val5=12, actionbutton1=6000,
                   flag4=6000, flag5=6001, flag6=6000, flag7=6000, flag8=6000, z1=1, z2=1000000, z3=1000000, z4=1000000,
                   mode1=1, mode2=1):
    """State 0"""
    while True:
        """State 1"""
        RemoveMyAggro()
        call = t106016000_x41(val1=val1, val2=val2, val3=val3, val4=val4, val5=val5, actionbutton1=actionbutton1,
                              flag4=flag4, flag5=flag5, flag6=flag6, flag7=flag7, flag8=flag8, z1=z1, z2=z2, z3=z3,
                              z4=z4, mode1=mode1, mode2=mode2)
        if CheckSelfDeath() or GetEventFlag(flag1):
            """State 3"""
            Label('L0')
            call = t106016000_x43(flag1=flag1, val2=val2, val3=val3)
            if not CheckSelfDeath() and not GetEventFlag(flag1):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(flag2) or GetEventFlag(flag3):
            """State 2"""
            call = t106016000_x42(val2=val2, val3=val3)
            if CheckSelfDeath() or GetEventFlag(flag1):
                Goto('L0')
            elif not GetEventFlag(flag2) and not GetEventFlag(flag3):
                continue
            elif GetEventFlag(9000):
                pass
        elif GetEventFlag(9000) or (IsPlayerDead() and not DoesSelfHaveSpEffect(9649)):
            pass
        """State 4"""
        assert t106016000_x69() and (not GetEventFlag(9000) and not IsPlayerDead())
    """Unused"""
    """State 5"""
    return 0

def t106016000_x58():
    """State 0,1"""
    assert t106016000_x59()
    """State 2"""
    return 0

def t106016000_x59():
    """State 0,1"""
    assert t106016000_x45(machine1=1104, val6=1104)
    """State 2"""
    return 0

def t106016000_x60():
    """State 0,1"""
    call = t106016000_x45(machine1=1201, val6=1201)
    if call.Get() == 1:
        """State 2"""
        assert t106016000_x39()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t106016000_x61():
    """State 0,1"""
    call = t106016000_x45(machine1=1300, val6=1300)
    if call.Get() == 1:
        """State 2"""
        assert t106016000_x39()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t106016000_x62():
    """State 0,1"""
    call = t106016000_x45(machine1=1301, val6=1301)
    if call.Get() == 1:
        """State 2"""
        assert t106016000_x39()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t106016000_x63():
    """State 0,1"""
    call = t106016000_x45(machine1=1302, val6=1302)
    if call.Get() == 1:
        """State 2"""
        assert t106016000_x39()
    elif call.Done():
        pass
    """State 3"""
    return 0

def t106016000_x64(text3=_, flag11=_, mode5=1):
    """State 0,5"""
    assert t106016000_x36() and CheckSpecificPersonTalkHasEnded(0)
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

def t106016000_x65(text2=_, mode4=1):
    """State 0,4"""
    assert t106016000_x36() and CheckSpecificPersonTalkHasEnded(0)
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

def t106016000_x66(text1=_, flag9=_, mode3=1):
    """State 0,5"""
    assert t106016000_x67() and CheckSpecificPersonTalkHasEnded(0)
    """State 2"""
    SetEventFlag(flag9, FlagState.On)
    """State 1"""
    TalkToPlayer(text1, -1, -1, 1)
    """State 4"""
    if mode3 == 0:
        pass
    else:
        """State 3"""
        ReportConversationEndToHavokBehavior()
    """State 6"""
    return 0

def t106016000_x67():
    """State 0,1"""
    ClearTalkProgressData()
    StopEventAnimWithoutForcingConversationEnd(0)
    ReportConversationEndToHavokBehavior()
    """State 2"""
    return 0

def t106016000_x68():
    """State 0,1"""
    assert t106016000_x45(machine1=1002, val6=1002)
    """State 2"""
    return 0

def t106016000_x69():
    """State 0,1"""
    assert t106016000_x35()
    """State 2"""
    return 0

def t106016000_x70():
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

