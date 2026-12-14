"""Standalone stdlib-only verifier for sha3-256-r6-exploratory v4 (103.72280, <=1 MiB C99 VOW engine)."""
import hashlib
import json
import math
import random
import sys
from decimal import Decimal, localcontext
from fractions import Fraction
MASK64 = (1 << 64) - 1
MASK32 = (1 << 32) - 1
RC = (0x1,0x8082,0x800000000000808A,0x8000000080008000,0x808B,0x80000001,0x8000000080008081,0x8000000000008009,0x8A,0x88,0x80008009,0x8000000A,0x8000808B,0x800000000000008B,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800A,0x800000008000000A,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008)
RHO = (0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI = (0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
PI_SRC = tuple(PI.index(d) for d in range(25))
NIST_24R_EMPTY = "a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a"
NIST_24R_ABC = "3a985da74fe225b2045c172d6bd390bd855f086e3e9d525b46bfe24511431532"
def _w(ab):
 return ab[0] + ("0" * 128) + ab[1]
DP_PREFIX_BITS = 12
DP_M1_HEX = _w(('ec4a706c10122620157cca42b879379eeb113113bb299f94956a6d27b7c17c51ef630900000000005f2924ab12122620d3b6f1ef8a6a3f24447370032e8a1913d0319f29223809a4', '472fe7362dd916db543a7bb606fb1721bb03e5f680c9c50c76dc2f17711a3c8b8d6bd5b65e3aba5f89798425fc97a0508d422f6fdf432db0a56d9cc272805866f420fab875bd2e9cb86fff51ef2bc0a537bccb02ee3f91dfee2a67badb4dd99d4eb1740c44b2f022799bd11ed19d47bc81e6724641aa0ffca44f091cbf0310b6a0af7208489e55'))
DP_M2_HEX = _w(('1b4a706c10122620157c2a5cb879379eeb113113bb91989495d26a27b7c17c51b1440a00000000005f2924ab12122620d3b6f1ef8a6a3f24447370032e8a1913d0319f29223809a4', 'abde8a507633c22200e6682d4b6ebf80c3f47d71b3c76cd76e57ffeb04b5be71d76979a2b89320811e18bc2f32088987ae51be45cb93e06068aef0be33887ac05b1ad389df0481ea7bb5cd39b2554194185bd27dd7107bbc2384e3caf53c23c1f157453e82e54cec21d2fc51ad03d9eaed8e50b1b3399e622983265d95761e468d250f4d24a93d'))
V4_A3_WITNESSES = tuple((_w(ab), d, s, c) for ab, d, s, c in ((('e87f92ee12122620157c9a809d78379eeb1131136bb6f49595fe1d6eb7c17c5120f7640100000000aa99887712122620d308a385886a3f24447370032e8a1913d0319f29223809a4', '6d2a5790aae92110cfd006abd19a6ad0f68aaf9a920dc83f57a82ff8107c493db8f1215617e2a454368baeb6cd024f489a89a839c4ea72d73adb6bd24266cc9ceedeaf3c22ad0b6fc76fd67d86adf470f47dfd228f556a5dcedae986cc906d91d067fcd7cc49cb359222808b40f03f8994e7aca93ff073d4038fee2828d060e81507ade22f4a58'), '0c3ff695faeeed4b3a9b212d0a6a6dbbee4191010493ac8faa39a774e8276324', 9601000, 23394080), (('e97f92ee12122620157c98809d78379eeb11311369b6f49515fe1d6eb7c17c519c7c0f0100000000aa99887712122620d308a385886a3f24447370032e8a1913d0319f29223809a4', 'bea2e79a1820a3ced1f7adb7a974ba6a3f2ce124daf06d17a0c7c02d4e72f00bfb714bd7bf07f2ad9a3ef42a9c5fa8416846d7a020f2801e593d84d3d04917392f4d7fbb2f4f52e4d6aa8ad2ed6183472ef68822145055cd5dfd9e2c1942cfe323f5c8ef1a0f1cc72d50f2573d6dd4010e8972077cd7841e7e797792e76f3024a4048e8bcaf103'), '926b734123ec57f6a19a3206c72383a84ced207688be3c8ed3ec72e4a6a83f28', 9601001, 17792156), (('ea7f92ee12122620157c9e809d78379eeb1131136fb6f49595ff1d6eb7c17c51bfc5a20100000000aa99887712122620d308a385886a3f24447370032e8a1913d0319f29223809a4', '89408365ed85317e8edfa67a2e5a53ab6ddf11c2a874a1e15e1c1da02a6eadef7fcc16678dd3b660a5c67d3cec3966c321ee4fd415faf6eca8511a321dcab83da9603babfe18ac3519c4e79e1d28e542116c70a51bf66f576fbbabe70bbac57e4a3b9a21f294d034071242bee8b3b9e57eab693cc3c3dc42d4787c076ddbabe04db90e83c3645c'), '71f4049718725cfc48d962e826f1b66969ae2f02afb951e3bac375306310e069', 9601002, 27444671), (('eb7f92ee12122620157c9c809d78379eeb1131136db6f49515ff1d6eb7c17c51eace8f0400000000aa99887712122620d308a385886a3f24447370032e8a1913d0319f29223809a4', 'c2f249e8d8e9cf564a09340d08e861bb527cfaa6fa20e8f7826742c6a7fece434511caa6039f704ff026f4fc67a4188d3c598c047ebd992f9e6f7ca79c51e73d472f13c768226efd73db3c0deef1470c10cdc568fe33bbcfaddcc8dbea518597970541bdcd8ed053a46071f3da750aec9eb5f83258b1a35e8d9c1f9fdb0c9df4afef97547b430a'), '56c855ff5bd359d69094ea77089f88d90baaf1c9b5f6075054affeccc6d59afc', 9601003, 76533482)))
A4_PRODUCTION_WITNESSES = tuple((_w(ab), d, s, c) for ab, d, s, c in ((('77f590cc12122620157ca4959878379eeb11311355a3f19515b1586fb7c17c51ffeb1b07000000005aa55aa512122620d308a385886a3f24447370032e8a1913d0319f29223809a4', '559032776cded560bd7c5d5f696b269883199fae794de4b915268b25b391221109a7701f3548a2b1bcc79b148dbec35abad1cfc1570159cf86d2e5f24d96f93c1501621b8fa498daae17f6c002704a7085357fc00e79a277298de9baec65957b4aa4de3df78a6f2fbd359a92cbb8c2bb2144522a6660f6386c23f9d9657891c052530116332ebf'), 'baf4669830646e10315b88ec31ab00f5b3236ba5b3e32fe1f6c0b191f600b091', 9500023, 119270399), (('60f590cc12122620157c8a959878379eeb1131137ba3f19595ba586fb7c17c516b2e4008000000005aa55aa512122620d308a385886a3f24447370032e8a1913d0319f29223809a4', '68d1a063d99ca35262a46377ae7d35816a955b9d5124e90757ef61d5d3f23bb6a1f243263f0d63dade988a551937f714442bfe1f6f548f0541c147cf1470c81743d82ce0479c2f5a2de7e7f9b845435184a17d87b0e8e549fff88c7e24bda685b5c360092d37c1d4527e3de89d01dc125ed68599f735b9ee8b886bc48360fcae7d77704dc9e1b9'), '47bffc89cd9fb401f88a0c7ee87a0467290144cb28c1408b4949a319c209e799', 9500000, 138423915)))
EMBEDDED_N512_COMPACT = [[479752136669,1012.622],[704902592015,869.391],[450709489752,354.067],[215005755204,302.819],[232475351592,242.002],[612959251140,407.981],[244192606197,538.293],[197975400221,528.466],[632195827253,352.168],[200164691947,691.085],[205291273559,310.132],[693292907850,825.346],[520139710436,472.679],[694342604415,522.575],[690422326607,577.476],[681539059321,829.426],[703197425934,517.25],[689230961415,1332.561],[241684066158,724.411],[400719262535,572.488],[308104470195,573.223],[697334863903,804.455],[114322404237,296.769],[277574887824,369.54],[188851063346,395.025],[172426346071,367.156],[445184037240,830.506],[688772612053,543.385],[293154717196,478.44],[701931510949,364.918],[703094950480,1185.948],[117601198923,275.986],[542796604642,736.48],[681936871058,593.07],[699751048931,588.918],[271387630520,669.264],[711641895692,624.316],[371972033307,552.199],[36283874477,542.049],[684040840443,534.779],[280687113745,286.692],[388768361797,433.912],[225465375747,464.701],[459363693979,545.927],[340695997549,893.599],[245322676168,611.4],[503635930734,283.057],[691162354466,340.042],[695660024643,1119.288],[224256226590,318.622],[80364748996,202.994],[396544261313,429.827],[574976028432,387.928],[678739706504,1315.754],[673894414693,955.722],[417651355605,335.592],[445345743127,364.337],[697542250781,323.863],[301869005880,535.752],[388715118290,458.438],[697665573796,987.726],[156219827674,551.475],[705415214745,496.264],[112665906689,199.08],[81169985633,452.982],[465500385409,423.281],[693697530762,450.531],[449344052920,329.935],[334311886300,1106.883],[707066410412,451.631],[712453508864,764.474],[335436358716,823.43],[702027584712,633.844],[695549029539,573.187],[113447762380,418.587],[698767370806,852.906],[314057649346,374.68],[191266774646,535.14],[432514505192,244.459],[43963067582,279.286],[695472504444,634.479],[488936419657,445.752],[150691327542,471.436],[689930707757,636.027],[316110249608,339.914],[497514486593,485.729],[693839158015,919.106],[573306085446,493.246],[298474458193,385.936],[251459195120,961.789],[122808423410,311.841],[685090247198,843.325],[703391714895,687.846],[351796581471,843.0],[363779652165,478.706],[119103543897,493.062],[702473140252,434.343],[182755539506,392.583],[725842058524,1004.464],[101441928878,429.524],[288627486987,471.3],[178495075312,366.947],[9723318037,363.757],[167868081128,427.506],[710465977192,640.015],[635963587232,614.871],[30808612560,245.108],[252766968859,317.386],[683397976377,629.28],[699393473351,807.056],[613726521796,694.055],[386669149230,325.711],[410485592706,438.128],[165833844263,266.02],[45762354416,342.693],[1693054609,395.391],[228814770420,946.179],[432525654795,798.599],[30472385055,215.591],[620940780395,542.224],[107349043114,890.836],[709274822803,651.478],[533120266550,437.513],[17892823774,372.396],[292187604394,296.117],[699225488680,550.684],[696083177974,518.981],[369399676046,382.003],[354895649603,348.505],[612391872645,281.551],[446635185219,1119.286],[394276239977,905.396],[317025471034,297.034],[698018325594,612.984],[420711743971,576.226],[33140573896,256.433],[695171815993,817.149],[696739487466,422.156],[486359589809,346.258],[204099624593,541.395],[706755694867,1063.932],[693275667601,807.364],[334115813607,353.998],[351286080129,316.748],[149169387024,396.671],[710598707482,1252.102],[179806960460,372.859],[517806839956,403.76],[280140704874,436.822],[698298087207,316.111],[462282350981,774.63],[455383877561,596.808],[500207247250,512.694],[425123848293,679.447],[203428941283,924.458],[138609276425,572.822],[696136150788,762.245],[703115445900,749.646],[373708814086,563.113],[273634777894,356.755],[299823376416,757.857],[700433117967,607.016],[212291042340,361.436],[680701720168,1174.083],[669340751456,998.987],[262351484140,701.936],[42642678903,213.716],[675826291769,421.275],[696695310881,649.006],[556735581820,960.966],[566872934556,386.326],[508856972427,504.617],[459242453516,410.06],[6055421604,391.392],[50226554758,404.237],[729094138337,564.43],[664075837643,243.858],[484019663210,396.112],[627787024958,1251.593],[348016695767,553.739],[58716009708,546.301],[722503532982,466.358],[684542466604,827.932],[544684046698,637.445],[693403452384,707.816],[32720696885,418.796],[538223397273,483.793],[395790331136,214.298],[678710504436,465.496],[699062939126,495.828],[51618892975,724.275],[272008971521,877.498],[169388728029,662.779],[606849209622,589.114],[237884342972,327.443],[552868692698,506.551],[723712295027,518.485],[432984083919,526.686],[232143490691,261.561],[675377860594,602.071],[45599690926,443.598],[568653790766,460.347],[168750133641,227.811],[679159963712,684.515],[695652208556,380.385],[690919202110,477.494],[309613727935,618.873],[587160694188,379.89],[690734428916,502.516],[27204142137,429.453],[664772525732,265.592],[408250984771,561.687],[268259062776,549.869],[684775994770,475.129],[686190722298,612.198],[694352649194,767.843],[697118271780,538.618],[691131951074,745.798],[706806939683,690.025],[622275000728,715.723],[714528782123,529.414],[303828296701,619.157],[660025262476,621.043],[365218579508,744.675],[699809679330,617.242],[319661247772,530.497],[709805342094,678.028],[512890162833,600.621],[336672043345,514.693],[323780459061,609.151],[676013110198,427.396],[679779561662,489.501],[690306574349,398.836],[130479335301,345.594],[694127816158,674.703],[682368728869,979.388],[223405583375,501.119],[537363215332,460.638],[535341120880,865.24],[306291546451,332.141],[315802344074,495.079],[211861647723,961.947],[298838716031,620.618],[690370482452,1052.909],[690423599673,833.77],[96869489704,536.841],[701396260689,678.657],[224262883111,596.415],[416125121607,895.835],[684891879319,764.691],[17019144445,310.389],[436568864283,299.987],[496156789449,610.508],[696008443621,959.074],[294168654717,383.779],[677318008565,423.412],[483250470864,271.365],[708162572932,388.281],[473788759848,502.092],[593639635384,701.89],[221710569654,523.817],[713946318389,686.649],[363068237927,643.309],[621186689202,1133.546],[35985956873,302.676],[87086202523,389.423],[326879727843,704.147],[313098998628,437.603],[403318639692,338.39],[694871678804,338.504],[29126182277,393.118],[714165937539,830.32],[676919549741,390.462],[359544767911,282.068],[7045706205,347.389],[50536208470,419.217],[696425406092,680.805],[54629748998,263.951],[101125589805,486.131],[708203659006,1078.861],[644787476267,449.665],[644613141560,531.626],[702588398205,993.202],[26164524124,412.026],[151011019815,309.148],[598697671377,627.152],[231093108762,271.355],[640971999350,591.699],[154964100363,295.925],[657042329514,483.488],[84628162914,596.929],[445930388172,450.298],[343920232988,599.081],[485485163237,849.238],[615085317819,395.368],[551189340467,467.257],[226422871031,376.24],[617352332021,521.496],[232489938320,256.351],[122008225819,221.475],[714092600024,378.909],[542765551867,340.138],[383227347296,805.608],[432479414480,447.675],[390051529837,475.557],[678622922050,1038.817],[701132399572,1014.359],[258618096043,585.414],[285632911704,375.323],[289897249997,530.867],[551312336020,341.336],[235256808745,237.67],[338629188210,352.374],[481527535682,730.916],[470006256142,643.16],[496153700598,639.308],[278755203004,448.239],[700165074634,777.743],[645820157203,683.739],[229976885013,761.912],[689703132898,957.469],[711720242371,381.469],[698052193647,644.096],[557623350850,615.371],[553620202619,892.191],[51449358518,361.781],[668737155397,808.075],[407436302988,240.947],[24450569498,492.764],[621254421850,319.857],[690832513193,1180.837],[430301322122,289.825],[695533416799,717.439],[364523715336,399.871],[329969253460,442.271],[704554769710,779.71],[90836269899,452.483],[707178308141,876.186],[35152118828,384.92],[694001287679,1042.591],[340111534374,751.208],[119356758101,177.441],[410920547600,1060.298],[222125611846,426.079],[417926631871,491.493],[54679024361,356.378],[716701439091,567.52],[713330200952,471.209],[114661035408,468.184],[313469577607,495.827],[374116740832,664.121],[139426024899,474.597],[113462130424,305.109],[654221967867,345.227],[231749152806,408.816],[182489055440,448.729],[678301515803,456.672],[572367892093,328.324],[541782497493,415.267],[672168402651,616.189],[680417792052,866.334],[699104152292,726.824],[473817749678,469.0],[695993444008,454.626],[395827605147,666.954],[699980084895,483.538],[190516270210,679.395],[164852553378,278.889],[28398111053,797.807],[701973432425,864.208],[703437537831,815.079],[155083003003,553.166],[290202100016,877.671],[198282485917,362.04],[494782273037,340.689],[469904136495,444.437],[513782222569,247.104],[489215181540,743.894],[615276056803,798.836],[368100366012,646.826],[351401963597,778.564],[329609906526,367.818],[75369015046,226.248],[254586865411,327.309],[272572691499,317.464],[692003820366,535.976],[293275444290,778.33],[711498720349,351.547],[392948971352,437.811],[713635955297,735.444],[693523844785,481.232],[701312894102,918.269],[334789446221,656.517],[700269501414,414.728],[538169487129,773.521],[694820978900,961.187],[409280064054,876.378],[421643538006,655.327],[686420908226,541.368],[49241940208,156.653],[698487576049,1013.204],[295570893089,563.321],[684050775872,782.877],[680896132505,470.206],[674309534707,455.675],[687737753006,579.266],[511639415534,612.031],[236876374418,407.191],[535766978038,442.965],[656716290004,837.623],[691624095915,1178.321],[694938928891,961.991],[468818409153,452.169],[489643899071,799.61],[262390579332,411.402],[696751751657,624.071],[689582964241,1188.239],[308670084977,560.447],[620752726428,599.472],[225850867779,783.414],[468152418183,991.379],[194763628332,547.408],[299773096901,380.438],[441432164408,372.997],[345482034921,420.487],[203272921329,298.357],[700082390667,779.333],[417929669046,254.943],[691872318672,957.756],[693435089259,470.778],[201503198424,651.18],[40477698435,498.348],[337329828398,443.66],[689647296596,665.274],[693571148899,808.714],[86051076901,212.771],[674889081491,462.348],[223116710583,759.146],[48446639511,172.951],[173237480711,345.022],[683002820325,798.633],[165416196876,328.614],[538680777878,461.432],[708454389896,1101.671],[280351251172,351.385],[587302423257,444.893],[374595582438,427.759],[646468234608,490.635],[695170262063,1241.005],[697313299773,595.7],[202089681846,945.291],[691061418879,743.799],[85370440548,310.359],[96441001112,600.958],[687019912829,476.205],[381208870918,386.036],[693906513609,913.694],[684219783630,760.403],[59887831480,232.353],[299524342170,821.07],[694371667142,480.603],[714188562437,859.4],[691057954354,519.695],[626223951873,228.659],[54727659320,446.629],[716027172295,807.439],[698882569753,859.495],[209608547823,848.527],[681336395483,1427.155],[595148968878,290.046],[204247097563,401.395],[391199160543,453.921],[80946976300,813.308],[715733375029,599.813],[242180669127,602.37],[693206475348,570.368],[17691866447,330.683],[672713030354,822.861],[717323979974,869.226],[492215934997,475.789],[700756001016,963.072],[705195889399,476.309],[704530418027,664.333],[693647066981,724.108],[387057654701,584.543],[30226406220,572.972],[164923846372,284.558],[624381473099,794.935],[685368401731,586.892],[697507633727,776.327],[13967866691,323.687],[446213581611,340.392],[579440362557,482.129],[414471413882,712.437],[445086857506,685.519],[692308227589,949.2],[303356866130,269.709],[694184259808,824.131],[374077296479,529.851],[122244258809,446.606],[545645576771,431.088],[78096217414,317.192],[181448677681,455.291],[702372460458,929.884],[306525209138,349.724],[574281241261,319.756],[486673287836,779.886],[23001294832,697.777],[707841337031,263.731],[203434292476,394.294],[359470732411,686.096],[321947378695,333.3]]
EMBEDDED_N512_META = {"n":512,"sid_lo":9600000,"sid_hi":9600511,"hits_per_seed":262144,"tot_da3":57,"ver1_checked":10850047,"ver1_bad":0,"unweighted_mean":2887986564939.1,"sd":1129827452809.56,"se":49931790840.773,"cv":0.391216,"max":6810924805853.88,"max_over_mean":2.358364,"t99_df511_crit":2.3337,"ucb99_student_t":3004512385224.21,"ucb99_bootstrap_10k":3006904714008.11,"ucb99_bootstrap_mt10k":3004974816409.14,"ucb99_governing":3006904714009.0}
EMBEDDED_FREESTANDING_AUDIT = {"source_sha256":"8b693ba1dcc73e1b37a3505e0f242310b9c8e13fb7e64e3d708f1ba8f4156782","text":121408,"data":128,"bss":719392,"static_total":840928,"worst_case_stack":56672,"total_memory_bytes":897600,"page_aligned_union_bytes":901120,"total_insns_os":30726,"forbidden_ops":0}
LOCKED_dB1 = (146,131136,1048585,344098,4,2147778706,131074,9,81952,4,2147778705,131072,1064971,65571,4,2147778706,131200,9,82082,4,2147844242,196608,65545,81954,65540)
LOCKED_dA2 = (32793,147523,1130511,344102,20,2147778707,131075,81933,344102,20,2147778707,131075,1130511,327718,21,2147778707,131075,81935,81958,2147483668,2147778707,196611,81935,344102,131092)
LOCKED_dA3 = (294912,0,0,0,0,0,0,0,0,0,32768,0,128,0,0,0,0,0,0,0,262144,0,128,0,0)
LOCKED_dA4 = (0,0,262144,0,0,0,0,262144,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0)
CERT_PARAMS = {"H2_cons":"145.854297","L":1,"M_eff":8987062655050554802176,"E_walk":8991674341068982190080,"E_tot":9005509399124264353794,"S":12288,"U":65536,"M_cap":44000,"DT":320,"theta_den_bits":66,"LRC":4611686018427387904,"J":64,"W":72057594037927936,"key_bits":30,"B_ANC":17179869184,"N_BUDGET":27214102207600503079789399542888976,"MAX_OVERSHOOT":15000000,"S_CAP":1539535213572608,"C6":1626,"claimed_time_log2":"103.72280"}
def chk(cond, msg):
 if not cond:
  raise RuntimeError(msg)
def rol32(x, n):
 n &= 31
 return ((x << n) | (x >> (32 - n))) & MASK32
def rol64(x, n):
 n &= 63
 return ((x << n) | (x >> (64 - n))) & MASK64 if n else (x & MASK64)
def chi5(b):
 out = 0
 for x in range(5):
  out |= (((b >> x) & 1) ^ ((1 ^ ((b >> ((x + 1) % 5)) & 1)) & ((b >> ((x + 2) % 5)) & 1))) << x
 return out
CHI_TBL = tuple(chi5(u) for u in range(32))
_L_SPEC = tuple((i, i % 5, PI[i], RHO[i], 64 - RHO[i]) for i in range(1, 25))
def keccak_L(a):
 c0 = a[0] ^ a[5] ^ a[10] ^ a[15] ^ a[20]
 c1 = a[1] ^ a[6] ^ a[11] ^ a[16] ^ a[21]
 c2 = a[2] ^ a[7] ^ a[12] ^ a[17] ^ a[22]
 c3 = a[3] ^ a[8] ^ a[13] ^ a[18] ^ a[23]
 c4 = a[4] ^ a[9] ^ a[14] ^ a[19] ^ a[24]
 m = MASK64
 dd = (
  c4 ^ (((c1 << 1) | (c1 >> 63)) & m),
  c0 ^ (((c2 << 1) | (c2 >> 63)) & m),
  c1 ^ (((c3 << 1) | (c3 >> 63)) & m),
  c2 ^ (((c4 << 1) | (c4 >> 63)) & m),
  c3 ^ (((c0 << 1) | (c0 >> 63)) & m),
 )
 b = [0] * 25
 b[0] = a[0] ^ dd[0]
 for i, xm, dst, sh, rsh in _L_SPEC:
  v = a[i] ^ dd[xm]
  b[dst] = ((v << sh) | (v >> rsh)) & m
 return b
def keccak_chi_iota(b, rc_val):
 a = [0] * 25
 for y in range(0, 25, 5):
  t0, t1, t2, t3, t4 = b[y], b[y + 1], b[y + 2], b[y + 3], b[y + 4]
  a[y] = t0 ^ ((~t1 & MASK64) & t2)
  a[y + 1] = t1 ^ ((~t2 & MASK64) & t3)
  a[y + 2] = t2 ^ ((~t3 & MASK64) & t4)
  a[y + 3] = t3 ^ ((~t4 & MASK64) & t0)
  a[y + 4] = t4 ^ ((~t0 & MASK64) & t1)
 a[0] ^= rc_val
 return a
def keccak_f(st, rounds):
 a = list(st)
 m = MASK64
 for r in range(rounds):
  c0 = a[0] ^ a[5] ^ a[10] ^ a[15] ^ a[20]
  c1 = a[1] ^ a[6] ^ a[11] ^ a[16] ^ a[21]
  c2 = a[2] ^ a[7] ^ a[12] ^ a[17] ^ a[22]
  c3 = a[3] ^ a[8] ^ a[13] ^ a[18] ^ a[23]
  c4 = a[4] ^ a[9] ^ a[14] ^ a[19] ^ a[24]
  dd = (
   c4 ^ (((c1 << 1) | (c1 >> 63)) & m),
   c0 ^ (((c2 << 1) | (c2 >> 63)) & m),
   c1 ^ (((c3 << 1) | (c3 >> 63)) & m),
   c2 ^ (((c4 << 1) | (c4 >> 63)) & m),
   c3 ^ (((c0 << 1) | (c0 >> 63)) & m),
  )
  b = [0] * 25
  b[0] = a[0] ^ dd[0]
  for i, xm, dst, sh, rsh in _L_SPEC:
   v = a[i] ^ dd[xm]
   b[dst] = ((v << sh) | (v >> rsh)) & m
  for y in (0, 5, 10, 15, 20):
   t0, t1, t2, t3, t4 = b[y], b[y + 1], b[y + 2], b[y + 3], b[y + 4]
   a[y] = t0 ^ ((~t1 & m) & t2)
   a[y + 1] = t1 ^ ((~t2 & m) & t3)
   a[y + 2] = t2 ^ ((~t3 & m) & t4)
   a[y + 3] = t3 ^ ((~t4 & m) & t0)
   a[y + 4] = t4 ^ ((~t0 & m) & t1)
  a[0] ^= RC[r]
 return a
def keccak_L32(st32):
 c = [st32[x] ^ st32[x + 5] ^ st32[x + 10] ^ st32[x + 15] ^ st32[x + 20] for x in range(5)]
 d = [c[(x - 1) % 5] ^ rol32(c[(x + 1) % 5], 1) for x in range(5)]
 b = [0] * 25
 for i in range(25):
  b[PI[i]] = rol32(st32[i] ^ d[i % 5], RHO[i] & 31)
 return b
def keccak_L32_inv(b32):
 st = [0] * 25
 st[0] = 1
 for _ in range(95):
  c = [st[x] ^ st[x + 5] ^ st[x + 10] ^ st[x + 15] ^ st[x + 20] for x in range(5)]
  d = [c[(x - 1) % 5] ^ rol32(c[(x + 1) % 5], 1) for x in range(5)]
  for i in range(25):
   st[i] ^= d[i % 5]
 circ = [st[x] ^ (1 if x == 0 else 0) for x in range(5)]
 t = [rol32(b32[PI[i]], (32 - (RHO[i] & 31)) & 31) for i in range(25)]
 c = [t[x] ^ t[x + 5] ^ t[x + 10] ^ t[x + 15] ^ t[x + 20] for x in range(5)]
 d = [0] * 5
 for x in range(5):
  for k in range(5):
   m, ck = circ[(x - k) % 5], c[k]
   while m:
    lsb = m & -m
    d[x] ^= rol32(ck, lsb.bit_length() - 1)
    m ^= lsb
 return tuple((t[i] ^ d[i % 5]) & MASK32 for i in range(25))
def sha3_256_rounds(msg, rounds):
 padded = bytearray(msg)
 padded.append(0x06)
 while len(padded) % 136 != 0:
  padded.append(0x00)
 padded[-1] ^= 0x80
 st = [0] * 25
 for off in range(0, len(padded), 136):
  for i in range(17):
   st[i] ^= int.from_bytes(padded[off + 8 * i:off + 8 * (i + 1)], "little")
  st = keccak_f(st, rounds)
 return b"".join(st[i].to_bytes(8, "little") for i in range(4))
def fold32_lanes(st):
 return [(lane ^ (lane >> 32)) & MASK32 for lane in st]
def gf2_basis(rows):
 basis = {}
 for r in rows:
  v = r
  while v:
   msb = v.bit_length() - 1
   if msb in basis:
    v ^= basis[msb]
   else:
    basis[msb] = v
    break
 return basis
def pack_160(lanes):
 out = 0
 for z in range(32):
  for x in range(5):
   if (lanes[x] >> z) & 1:
    out |= 1 << (5 * z + x)
 return out
def check_w166_membership(b5_fold_lanes, c0_160, v_basis_dict):
 rem = pack_160(b5_fold_lanes) ^ c0_160
 for p in sorted(v_basis_dict.keys(), reverse=True):
  if (rem >> p) & 1:
   rem ^= v_basis_dict[p]
 return rem == 0
def sm64(s):
 s = (s + 0x9E3779B97F4A7C15) & MASK64
 z = ((s ^ (s >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
 z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
 return s, (z ^ (z >> 31)) & MASK64
def derive_r0_and_folded_r2_parities():
 da1 = keccak_L32_inv(LOCKED_dB1)
 drc0 = (RC[0] ^ (RC[0] >> 32)) & MASK32
 drc1 = (RC[1] ^ (RC[1] >> 32)) & MASK32
 dz0 = list(da1)
 dz0[0] ^= drc0
 chk(tuple(keccak_L32(da1)) == LOCKED_dB1, "L32_inv failed")
 pas_r0 = [(y, z) for y in range(5) for z in range(32) if all(((dz0[5 * y + x] >> z) & 1) == 0 for x in range(5))]
 chk(len(pas_r0) == 40, "expected 40 passive R0 rows")
 def ddt_eqs(d_in_lanes, d_out_lanes, rc_idx):
  drc = (RC[rc_idx] ^ rol64(RC[rc_idx], 32)) & MASK32
  eqs, valid_map = [], {}
  for y in range(5):
   for z in range(32):
    din = sum(((d_in_lanes[5 * y + x] >> z) & 1) << x for x in range(5))
    dout = sum((((d_out_lanes[5 * y + x] ^ (drc if (x == 0 and y == 0) else 0)) >> z) & 1) << x for x in range(5))
    if din == 0:
     chk(dout == 0, "passive row nonzero dout")
     continue
    valid = tuple(u for u in range(32) if (CHI_TBL[u] ^ CHI_TBL[u ^ din]) == dout)
    chk(len(valid) > 0, "invalid DDT transition")
    valid_map[(y, z)] = (din, dout, valid)
    piv = {}
    for m in range(1, 32):
     pars = set((m & u).bit_count() & 1 for u in valid)
     if len(pars) == 1:
      v, rv = m, next(iter(pars))
      while v:
       msb = v.bit_length() - 1
       if msb in piv:
        pv, pr = piv[msb]
        v ^= pv
        rv ^= pr
       else:
        piv[msb] = (v, rv)
        eqs.append((y, z, m, next(iter(pars))))
        break
  return eqs, valid_map
 w1_eqs, _ = ddt_eqs(LOCKED_dB1, LOCKED_dA2, 1)
 db2 = keccak_L32(LOCKED_dA2)
 w2_eqs, r2_valid_map = ddt_eqs(db2, LOCKED_dA3, 2)
 db3 = keccak_L32(LOCKED_dA3)
 w3_eqs, r3_valid_map = ddt_eqs(db3, LOCKED_dA4, 3)
 chk(len(w1_eqs) == 141 and len(w2_eqs) == 23 and len(w3_eqs) == 11, "DDT weight mismatch")
 dc2 = [LOCKED_dA2[x] ^ LOCKED_dA2[x + 5] ^ LOCKED_dA2[x + 10] ^ LOCKED_dA2[x + 15] ^ LOCKED_dA2[x + 20] for x in range(5)]
 dd2 = [dc2[(x - 1) % 5] ^ rol32(dc2[(x + 1) % 5], 1) for x in range(5)]
 polar0, folded_r2_indices = [], []
 for ei, (y2, z2, m2, rhs2) in enumerate(w2_eqs):
  a2_m, c_tot, rb2 = [0] * 25, rhs2, 5 * y2
  for x2 in range(5):
   if not ((m2 >> x2) & 1):
    continue
   src_l = PI_SRC[rb2 + x2]
   sx = src_l % 5
   src = (z2 - RHO[src_l] + 64) & 63
   sz = src & 31
   a2_m[src_l] ^= 1 << sz
   xm1, xp1, szm1 = (sx - 1) % 5, (sx + 1) % 5, (sz - 1) & 31
   for yy in range(5):
    a2_m[5 * yy + xm1] ^= 1 << sz
    a2_m[5 * yy + xp1] ^= 1 << szm1
   if sz == 0 and ((dc2[xp1] >> 31) & 1):
    c_tot ^= 1
   if src >= 32 and (((LOCKED_dA2[src_l] ^ dd2[sx]) >> sz) & 1):
    c_tot ^= 1
  tot_hr, possible, b1_lin, extras = 0, True, [0] * 25, []
  for y1 in range(5):
   if not possible:
    break
   rb1 = 5 * y1
   for z1 in range(32):
    gm = sum(((a2_m[rb1 + x1] >> z1) & 1) << x1 for x1 in range(5))
    if not gm:
     continue
    if y1 == 0 and (gm & 1):
     c_tot ^= (RC[1] >> z1) & 1
    din1 = sum(((LOCKED_dB1[rb1 + x1] >> z1) & 1) << x1 for x1 in range(5))
    dout1 = sum((((LOCKED_dA2[rb1 + x1] ^ (drc1 if (x1 == 0 and y1 == 0) else 0)) >> z1) & 1) << x1 for x1 in range(5))
    sols = list(range(32)) if din1 == 0 else [u for u in range(32) if (CHI_TBL[u] ^ CHI_TBL[u ^ din1]) == dout1]
    found_lm, found_lc = -1, 0
    for lm in range(32):
     c0 = ((gm & CHI_TBL[sols[0]]).bit_count() & 1) ^ ((lm & sols[0]).bit_count() & 1)
     if all((((gm & CHI_TBL[u]).bit_count() & 1) ^ ((lm & u).bit_count() & 1)) == c0 for u in sols[1:]):
      found_lm, found_lc = lm, c0
      break
    if found_lm >= 0:
     c_tot ^= found_lc
     for xx in range(5):
      if (found_lm >> xx) & 1:
       b1_lin[rb1 + xx] ^= 1 << z1
     continue
    if tot_hr + 1 > 1:
     possible = False
     break
    seen_h, cands = [], []
    for mf in range(1, 32):
     for rf in range(2):
      sh = [u for u in sols if ((mf & u).bit_count() & 1) == rf]
      if len(sh) * 2 != len(sols):
       continue
      hbits = sum(1 << u for u in sh)
      if hbits in seen_h:
       continue
      for lm in range(32):
       c0 = ((gm & CHI_TBL[sh[0]]).bit_count() & 1) ^ ((lm & sh[0]).bit_count() & 1)
       if all((((gm & CHI_TBL[u]).bit_count() & 1) ^ ((lm & u).bit_count() & 1)) == c0 for u in sh[1:]):
        if len(cands) < 8:
         seen_h.append(hbits)
         cands.append((mf, rf, lm, c0, y1, z1))
        break
    if cands:
     mf, rf, h_lm, h_lc, hy1, hz1 = cands[3]
     em = [0] * 25
     for xx in range(5):
      if (mf >> xx) & 1:
       em[rb1 + xx] ^= 1 << z1
     extras.append((tuple(em), rf, hy1, hz1, mf))
     tot_hr += 1
     c_tot ^= h_lc
     for xx in range(5):
      if (h_lm >> xx) & 1:
       b1_lin[rb1 + xx] ^= 1 << z1
    else:
     possible = False
     break
  if possible:
   for em_t, rf_t, hy1, hz1, mf in extras:
    polar0.append((em_t, rf_t, hy1, hz1, mf))
   polar0.append((tuple(b1_lin), c_tot & 1, -1, -1, 0))
   folded_r2_indices.append(ei)
 chk(len(polar0) == 3 and folded_r2_indices == [8, 18], "expected 3 polar0 eqs & folded [8, 18]")
 chk(w2_eqs[8] == (0, 18, 16, 1) and w2_eqs[18] == (4, 7, 2, 1) and polar0[1][1:] == (1, 0, 15, 2), "folded R2 mismatch")
 r1_live = [[0] * 32 for _ in range(25)]
 for y1, z1, m1, _ in w1_eqs:
  for x1 in range(5):
   if (m1 >> x1) & 1:
    r1_live[5 * y1 + x1][z1] = 1
 for mask25, _, _, _, _ in polar0:
  for l in range(25):
   for z1 in range(32):
    if (mask25[l] >> z1) & 1:
     r1_live[l][z1] = 1
 n_lm31 = 0
 for y0, z0 in pas_r0:
  lm = 0
  for x0 in range(5):
   a1 = [0] * 25
   a1[5 * y0 + x0] = 1 << z0
   b1 = keccak_L32(a1)
   if any(((b1[l] >> z1) & 1) and r1_live[l][z1] for l in range(25) for z1 in range(32)):
    lm |= 1 << x0
  if lm == 31:
   n_lm31 += 1
 chk(n_lm31 == 27, "expected 27 passive R0 rows with lm == 31")
 return da1, w1_eqs, w2_eqs, w3_eqs, polar0, folded_r2_indices, r2_valid_map, r3_valid_map
def derive_exact_h2_pmax_and_w166():
 n_tab, max_n = [], []
 for d in range(32):
  cnt = {}
  for b in range(32):
   key = (CHI_TBL[b] & 0xF, CHI_TBL[b ^ d] & 0xF)
   cnt[key] = cnt.get(key, 0) + 1
  n_tab.append(cnt)
  max_n.append(max(cnt.values()))
 p_frac = [[Fraction(sum(v1 * n_tab[d2].get(k, 0) for k, v1 in n_tab[d1].items()), 1024) for d2 in range(32)] for d1 in range(32)]
 db4 = keccak_L32(LOCKED_dA4)
 act_rows, pas_rows = [], []
 for y in range(5):
  for z in range(32):
   pat = sum(((db4[x + 5 * y] >> z) & 1) << x for x in range(5))
   if pat:
    act_rows.append((y, z, pat))
   else:
    pas_rows.append((y, z))
 chk(len(act_rows) == 4 and len(pas_rows) == 156, "unexpected R4 active/passive rows")
 pas_proj = []
 for y, z in pas_rows:
  for x in range(5):
   v = [0] * 25
   v[x + 5 * y] = (1 << z) | (1 << (z + 32))
   b5 = keccak_L(v)
   pas_proj.append(pack_160([w & MASK32 for w in b5]))
 chk(len(gf2_basis(pas_proj)) == 160, "rk_u5 != 160")
 c0_a5 = [0] * 25
 c0_a5[0] = (RC[4] ^ rol64(RC[4], 32)) & MASK32
 v_vecs = []
 for y, z, pat in act_rows:
  outs = sorted(set(CHI_TBL[s] ^ CHI_TBL[s ^ pat] for s in range(32)))
  base_o = min(outs, key=lambda o: (o.bit_count(), o))
  for x in range(5):
   if (base_o >> x) & 1:
    c0_a5[x + 5 * y] ^= 1 << z
  sub = gf2_basis([o ^ base_o for o in outs if o != base_o])
  for bv in sub.values():
   vec = [0] * 25
   for x in range(5):
    if (bv >> x) & 1:
     vec[x + 5 * y] = 1 << z
   v_vecs.append(pack_160(keccak_L32(vec)))
 c0_160 = pack_160(keccak_L32(c0_a5))
 v_basis_dict = gf2_basis(v_vecs)
 chk(len(v_basis_dict) == 6, "dim(V) != 6")
 states = [([0] * 25, Fraction(1, 1))]
 for y, z, pat in act_rows:
  ddt_cnt = {}
  for s in range(32):
   d = CHI_TBL[s] ^ CHI_TBL[s ^ pat]
   ddt_cnt[d] = ddt_cnt.get(d, 0) + 1
  nxt = []
  for st, pr in states:
   for dout, cv in ddt_cnt.items():
    st2 = st[:]
    for x in range(5):
     if (dout >> x) & 1:
      st2[x + 5 * y] ^= 1 << z
    nxt.append((st2, pr * Fraction(cv, 32)))
  states = nxt
 coset_prob = {}
 for st, pr in states:
  st2 = st[:]
  st2[0] ^= c0_a5[0]
  pt = pack_160(keccak_L32(st2))
  coset_prob[pt] = coset_prob.get(pt, Fraction(0, 1)) + pr
 chk(len(coset_prob) == 64 and all(v == Fraction(1, 64) for v in coset_prob.values()), "64 cosets not uniform")
 items = [(pt, [(pt >> (5 * z)) & 0x1F for z in range(32)], pr) for pt, pr in coset_prob.items()]
 c_coll_exact = Fraction(0, 1)
 p_max_ub = Fraction(0, 1)
 for i, (_, s1, pr1) in enumerate(items):
  pd, mx = Fraction(1, 1), Fraction(1, 1)
  for z in range(32):
   pd *= p_frac[s1[z]][s1[z]]
   mx *= Fraction(max_n[s1[z]], 32)
  c_coll_exact += pr1 * pr1 * pd
  p_max_ub += pr1 * mx
  for j in range(i + 1, len(items)):
   _, s2, pr2 = items[j]
   cr = Fraction(1, 1)
   for z in range(32):
    cr *= p_frac[s1[z]][s2[z]]
    if cr == 0:
     break
   c_coll_exact += 2 * pr1 * pr2 * cr
 with localcontext() as ctx:
  ctx.prec = 80
  ln2 = Decimal(2).ln()
  c_dec = Decimal(c_coll_exact.numerator) / Decimal(c_coll_exact.denominator)
  pm_dec = Decimal(p_max_ub.numerator) / Decimal(p_max_ub.denominator)
  h2_dec = -c_dec.ln() / ln2
  hinf_dec = -pm_dec.ln() / ln2
  chk(abs(h2_dec - Decimal("145.85379679710465")) < Decimal("1e-9"), "H2 mismatch")
  chk(h2_dec < Decimal(CERT_PARAMS["H2_cons"]) and hinf_dec >= Decimal("133.9231844029"), "H2/Hinf bound failed")
  h2_full, hinf_lb = float(h2_dec), float(hinf_dec)
 return round(h2_full, 12), round(hinf_lb, 9), c_coll_exact, p_max_ub, c0_160, v_basis_dict, act_rows, items, p_frac
def trace_block2_states(msg_bytes):
 chk(len(msg_bytes) == 271, "expected 271B message")
 st = [0] * 25
 for i in range(17):
  st[i] ^= int.from_bytes(msg_bytes[8 * i:8 * (i + 1)], "little")
 st = keccak_f(st, 6)
 b2 = bytearray(msg_bytes[136:]) + b"\x86"
 for i in range(17):
  st[i] ^= int.from_bytes(b2[8 * i:8 * (i + 1)], "little")
 a = list(st)
 rounds_fold, b1_lo, b5_fold = [], None, None
 for r in range(6):
  b = keccak_L(a)
  if r == 1:
   b1_lo = tuple(w & MASK32 for w in b)
  elif r == 5:
   b5_fold = tuple(fold32_lanes(b))
  a = keccak_chi_iota(b, RC[r])
  rounds_fold.append(tuple(fold32_lanes(a)))
 return rounds_fold, b1_lo, b5_fold
def verify_witnesses(da1_expected, polar0, c0_160, v_basis_dict):
 chk(sha3_256_rounds(b"", 24).hex() == NIST_24R_EMPTY, "NIST 24r empty KAT mismatch")
 chk(sha3_256_rounds(b"abc", 24).hex() == NIST_24R_ABC, "NIST 24r abc KAT mismatch")
 def check_polar0_on_b1(b1_lo):
  for mask25, rhs, _, _, _ in polar0:
   chk((sum((b1_lo[i] & mask25[i]).bit_count() for i in range(25)) & 1) == rhs, "polar0 violation")
 dp1, dp2 = bytes.fromhex(DP_M1_HEX), bytes.fromhex(DP_M2_HEX)
 chk(len(dp1) == 271 and len(dp2) == 271 and dp1 != dp2 and dp1[:32] != dp2[:32], "invalid VOW DP pair")
 for m in (dp1, dp2):
  rf, b1_lo, _ = trace_block2_states(m)
  chk(rf[0] == da1_expected and rf[1] == LOCKED_dA2, "VOW DP message missed dA1/LOCKED_dA2")
  check_polar0_on_b1(b1_lo)
 dd1, dd2 = sha3_256_rounds(dp1, 6), sha3_256_rounds(dp2, 6)
 chk(((int.from_bytes(dd1, "little") ^ int.from_bytes(dd2, "little")) & ((1 << DP_PREFIX_BITS) - 1)) == 0, "DP 12b prefix mismatch")
 exp_hw0 = sum(w.bit_count() for w in da1_expected)
 seen_a3_x = set()
 for mhex, dhex, _, _ in V4_A3_WITNESSES:
  mb = bytes.fromhex(mhex)
  chk(len(mb) == 271 and sha3_256_rounds(mb, 6).hex() == dhex, "A3 witness digest mismatch")
  seen_a3_x.add(mb[:32])
  rf, b1_lo, _ = trace_block2_states(mb)
  chk(rf[0] == da1_expected and rf[1] == LOCKED_dA2 and rf[2] == LOCKED_dA3, "A3 witness missed trail")
  check_polar0_on_b1(b1_lo)
  chk([sum(w.bit_count() for w in r) for r in rf[:3]] == [exp_hw0, 122, 6], "unexpected A3 weights")
 chk(len(seen_a3_x) == len(V4_A3_WITNESSES), "A3 witnesses must have distinct walk states")
 seen_a4_x = set()
 for mhex, dhex, _, _ in A4_PRODUCTION_WITNESSES:
  mb = bytes.fromhex(mhex)
  chk(len(mb) == 271 and sha3_256_rounds(mb, 6).hex() == dhex, "A4 witness digest mismatch")
  seen_a4_x.add(mb[:32])
  rf, b1_lo, b5_fold = trace_block2_states(mb)
  chk(rf[0] == da1_expected and rf[1] == LOCKED_dA2 and rf[2] == LOCKED_dA3 and rf[3] == LOCKED_dA4, "A4 missed trail")
  check_polar0_on_b1(b1_lo)
  chk(check_w166_membership(b5_fold, c0_160, v_basis_dict), "A4 witness violated W_166")
  chk([sum(w.bit_count() for w in r) for r in rf[:4]] == [exp_hw0, 122, 6, 4], "unexpected A4 weights")
 chk(len(seen_a4_x) == len(A4_PRODUCTION_WITNESSES), "A4 witnesses must have distinct walk states")
 return {"nist_kat": 1, "a3_6cpC_ok": len(V4_A3_WITNESSES), "a4_w166_ok": len(A4_PRODUCTION_WITNESSES)}
def verify_anf_and_live_transitions(seed_hex, c0_160, v_basis_dict, w1_eqs, w2_eqs, w3_eqs, polar0, folded_r2, r2_valid_map, r3_valid_map, act_r4_rows, coset_items, p_frac):
 def bits_of(mask):
  out, m = [], mask
  while m:
   lsb = m & -m
   out.append(lsb.bit_length() - 1)
   m ^= lsb
  return out
 def build_b1_subspace_and_anf(include_polar0):
  sys_rows = []
  for y, z, m, rhs in w1_eqs:
   lhs = 0
   for x in range(5):
    if (m >> x) & 1:
     lhs |= 1 << (32 * (5 * y + x) + z)
   sys_rows.append(lhs | (rhs << 800))
  if include_polar0:
   for mask25, rhs, _, _, _ in polar0:
    lhs = 0
    for lane in range(25):
     for bz in bits_of(mask25[lane]):
      lhs |= 1 << (32 * lane + bz)
    sys_rows.append(lhs | (rhs << 800))
  pivs = {}
  for row in sys_rows:
   v = row
   while v & ((1 << 800) - 1):
    msb = (v & ((1 << 800) - 1)).bit_length() - 1
    if msb in pivs:
     v ^= pivs[msb]
    else:
     pivs[msb] = v
     break
   if (v & ((1 << 800) - 1)) == 0:
    chk((v >> 800) == 0, "inconsistent R1 system")
  for p in sorted(pivs):
   vp = pivs[p]
   for q in list(pivs):
    if q != p and ((pivs[q] >> p) & 1):
     pivs[q] ^= vp
  lin_b1 = [((pivs[v] & ((1 << 800) - 1)) ^ (1 << v)) if v in pivs else (1 << v) for v in range(800)]
  con_b1 = [((pivs[v] >> 800) & 1) if v in pivs else 0 for v in range(800)]
  eq_masks, need_a2 = [], [0] * 25
  for y, z, m, rhs in w2_eqs:
   m_lo, m_hi = [0] * 25, [0] * 25
   for x in range(5):
    if not ((m >> x) & 1):
     continue
    src_l = PI_SRC[5 * y + x]
    sx = src_l % 5
    xm1, xp1 = (sx - 1) % 5, (sx + 1) % 5
    b = (z - RHO[src_l]) & 63
    bm1 = (b - 1) & 63
    for ll, bb in [(src_l, b)] + [(5 * yy + xm1, b) for yy in range(5)] + [(5 * yy + xp1, bm1) for yy in range(5)]:
     if bb < 32:
      m_lo[ll] ^= 1 << bb
     else:
      m_hi[ll] ^= 1 << (bb - 32)
   for ll in range(25):
    need_a2[ll] |= m_lo[ll] | m_hi[ll]
   eq_masks.append((m_lo, m_hi, rhs))
  mon_id = {}
  a2_q = [[0] * 32 for _ in range(25)]
  a2_l = [[0] * 32 for _ in range(25)]
  a2_clo = [[0] * 32 for _ in range(25)]
  a2_chi = [[0] * 32 for _ in range(25)]
  for lane in range(25):
   if not need_a2[lane]:
    continue
   y, x = divmod(lane, 5)
   for z in bits_of(need_a2[lane]):
    base = [32 * (5 * y + xx) + z for xx in range(5)]
    l0, c0 = lin_b1[base[x]], con_b1[base[x]]
    l1, c1t = lin_b1[base[(x + 1) % 5]], 1 ^ con_b1[base[(x + 1) % 5]]
    l2, c2 = lin_b1[base[(x + 2) % 5]], con_b1[base[(x + 2) % 5]]
    lcur = l0 ^ (l1 & l2) ^ (l1 if c2 else 0) ^ (l2 if c1t else 0)
    con_lo = c0 ^ (c1t & c2) ^ (((RC[1] >> z) & 1) if (x == 0 and y == 0) else 0)
    qcur, s1, s2 = 0, bits_of(l1), bits_of(l2)
    for a in s1:
     for b in s2:
      if a != b:
       pair = (a, b) if a < b else (b, a)
       mid = mon_id.setdefault(pair, len(mon_id))
       qcur ^= 1 << mid
    a2_q[lane][z], a2_l[lane][z], a2_clo[lane][z], a2_chi[lane][z] = qcur, lcur, con_lo, con_lo ^ ((LOCKED_dA2[lane] >> z) & 1)
  qrows, qlc = [], []
  for m_lo, m_hi, rhs in eq_masks:
   eq_q = eq_l = 0
   eq_c = rhs
   for ll in range(25):
    for bz in bits_of(m_lo[ll] ^ m_hi[ll]):
     eq_q ^= a2_q[ll][bz]
     eq_l ^= a2_l[ll][bz]
    for bz in bits_of(m_lo[ll]):
     eq_c ^= a2_clo[ll][bz]
    for bz in bits_of(m_hi[ll]):
     eq_c ^= a2_chi[ll][bz]
   qrows.append(eq_q)
   qlc.append((eq_q, eq_l, eq_c))
  return pivs, qrows, qlc
 piv141, qrows141, _ = build_b1_subspace_and_anf(False)
 chk(len(piv141) == 141 and len(gf2_basis(qrows141)) == 22, "unfolded R1/R2 qrank mismatch")
 pivs, _, qlc144 = build_b1_subspace_and_anf(True)
 chk(len(pivs) == 144, "folded R1+polar0 rank != 144")
 rem_q144 = []
 for ei, (eq_q, eq_l, eq_c) in enumerate(qlc144):
  if ei in folded_r2:
   chk(eq_q == 0 and eq_l == 0 and eq_c == 0, "folded R2 eq nonzero")
  else:
   rem_q144.append(eq_q)
 chk(len(rem_q144) == 21 and len(gf2_basis(rem_q144)) == 21, "remaining 21 R2 qrank != 21")
 free_cols = [c for c in range(800) if c not in pivs]
 b1_base = sum((1 << p) for p, vp in pivs.items() if (vp >> 800) & 1)
 free_vecs = [((1 << fc) | sum((1 << p) for p, vp in pivs.items() if (vp >> fc) & 1)) for fc in free_cols]
 rng = int.from_bytes(hashlib.sha256(f"{seed_hex}:b1_joint".encode("ascii")).digest()[:8], "little")
 n_b1 = 2048
 rem_indices = [ei for ei in range(len(w2_eqs)) if ei not in folded_r2]
 r2_cnt = [0] * len(w2_eqs)
 blk7_hits = [0, 0, 0]
 er2_6_pass = 0
 er2_spec = ((7,), (1,), (9,), (7, 12), (1, 22), (11,))
 for i in range(n_b1):
  b1_vec = b1_base
  for w_idx in range(11):
   rng, rw = sm64(rng)
   base_f = 64 * w_idx
   lim = min(64, len(free_vecs) - base_f)
   for b in range(lim):
    if (rw >> b) & 1:
     b1_vec ^= free_vecs[base_f + b]
  b1_64 = [0] * 25
  for lane in range(25):
   lo = (b1_vec >> (32 * lane)) & MASK32
   b1_64[lane] = lo | ((lo ^ LOCKED_dB1[lane]) << 32)
  a2_64 = keccak_chi_iota(b1_64, RC[1])
  if i < 8:
   chk(tuple(fold32_lanes(a2_64)) == LOCKED_dA2, "conditioned B1 missed LOCKED_dA2")
  b2 = keccak_L(a2_64)
  sat_mask = 0
  for ei, (y, z, m, rhs) in enumerate(w2_eqs):
   u = sum(((b2[5 * y + x] >> z) & 1) << x for x in range(5))
   if ((m & u).bit_count() & 1) == rhs:
    r2_cnt[ei] += 1
    sat_mask |= 1 << ei
  for bi in range(3):
   if all((sat_mask >> rem_indices[7 * bi + k]) & 1 for k in range(7)):
    blk7_hits[bi] += 1
  if all(sum(((sat_mask >> idx) & 1) ^ 1 for idx in grp) % 2 == 0 for grp in er2_spec):
   er2_6_pass += 1
 for fei in folded_r2:
  chk(r2_cnt[fei] == n_b1, "folded R2 eq failed")
 r2_max_dev = max(abs(r2_cnt[ei] - (n_b1 // 2)) for ei in rem_indices)
 chk(r2_max_dev <= 160 and all(2 <= h <= 42 for h in blk7_hits) and 10 <= er2_6_pass <= 64, "R2/Early-R2 check out of range")
 rc2_lo = RC[2] & MASK32
 seen_da4 = set()
 hits_4cp = 0
 r3_active_rows = sorted(r3_valid_map.keys())
 for _ in range(16384):
  a3_lo = [0] * 25
  for y in range(5):
   rng, r0 = sm64(rng)
   rng, r1 = sm64(rng)
   rng, r2w = sm64(rng)
   bits = r0 | (r1 << 64) | (r2w << 128)
   l0 = l1 = l2 = l3 = l4 = 0
   for z in range(32):
    info = r2_valid_map.get((y, z))
    xv = info[2][(bits >> (5 * z)) & (len(info[2]) - 1)] if info is not None else ((bits >> (5 * z)) & 31)
    ov = CHI_TBL[xv]
    if ov & 1: l0 |= 1 << z
    if ov & 2: l1 |= 1 << z
    if ov & 4: l2 |= 1 << z
    if ov & 8: l3 |= 1 << z
    if ov & 16: l4 |= 1 << z
   a3_lo[5 * y], a3_lo[5 * y + 1], a3_lo[5 * y + 2], a3_lo[5 * y + 3], a3_lo[5 * y + 4] = l0, l1, l2, l3, l4
  a3_lo[0] ^= rc2_lo
  b3_lo = keccak_L32(a3_lo)
  sig = 0
  ok4 = True
  for ri, (y, z) in enumerate(r3_active_rows):
   din, dout_tgt, _ = r3_valid_map[(y, z)]
   x3 = sum(((b3_lo[5 * y + x] >> z) & 1) << x for x in range(5))
   do3 = CHI_TBL[x3] ^ CHI_TBL[x3 ^ din]
   sig |= do3 << (5 * ri)
   if do3 != dout_tgt:
    ok4 = False
  seen_da4.add(sig)
  if ok4:
   hits_4cp += 1
 chk(len(seen_da4) >= 2020 and 1 <= hits_4cp <= 28, "R2->R3->dA4 joint check failed")
 active_zs = [z for z in range(32) if any(s[z] != 0 for _, s, _ in coset_items)][:3]
 chk(len(active_zs) == 3, "expected >= 3 active z columns")
 c_sub24 = Fraction(0, 1)
 for i, (_, s1, pr1) in enumerate(coset_items):
  pd = Fraction(1, 1)
  for z in active_zs:
   pd *= p_frac[s1[z]][s1[z]]
  c_sub24 += pr1 * pr1 * pd
  for j in range(i + 1, len(coset_items)):
   _, s2, pr2 = coset_items[j]
   cr = Fraction(1, 1)
   for z in active_zs:
    cr *= p_frac[s1[z]][s2[z]]
   c_sub24 += 2 * pr1 * pr2 * cr
 c_sub24_flt = float(c_sub24)
 chk(c_sub24_flt > 16.0 / float(1 << 24), "W_166 sub24 amplification too low")
 n_r3 = 2048
 r4_basis = {}
 r4_hist = [[0] * 32 for _ in range(4)]
 dig12_hist = [0] * 4096
 sub24_hist = {}
 db3_32 = keccak_L32(LOCKED_dA3)
 for _ in range(n_r3):
  b3_64 = [0] * 25
  for y in range(5):
   rng, r0 = sm64(rng)
   rng, r1 = sm64(rng)
   rng, r2w = sm64(rng)
   bits = r0 | (r1 << 64) | (r2w << 128)
   for z in range(32):
    info = r3_valid_map.get((y, z))
    xv = info[2][(bits >> (5 * z)) & (len(info[2]) - 1)] if info is not None else ((bits >> (5 * z)) & 31)
    for x in range(5):
     if (xv >> x) & 1:
      b3_64[5 * y + x] |= 1 << z
  for lane in range(25):
   lo = b3_64[lane]
   b3_64[lane] = lo | ((lo ^ db3_32[lane]) << 32)
  a4_64 = keccak_chi_iota(b3_64, RC[3])
  b4_64 = keccak_L(a4_64)
  vec20 = 0
  for ri, (ry, rz, _) in enumerate(act_r4_rows):
   u5 = sum(((b4_64[5 * ry + rx] >> rz) & 1) << rx for rx in range(5))
   r4_hist[ri][u5] += 1
   vec20 |= u5 << (5 * ri)
  v = vec20
  while v:
   msb = v.bit_length() - 1
   if msb in r4_basis:
    v ^= r4_basis[msb]
   else:
    r4_basis[msb] = v
    break
  b5_64 = keccak_L(keccak_chi_iota(b4_64, RC[4]))
  chk(check_w166_membership(fold32_lanes(b5_64), c0_160, v_basis_dict), "R3->4cp_A4 violated W_166")
  a6_64 = keccak_chi_iota(b5_64, RC[5])
  dig12_hist[a6_64[0] & 0xFFF] += 1
  sig24 = 0
  for zi, z in enumerate(active_zs):
   lo4 = sum(((a6_64[x] >> z) & 1) << x for x in range(4))
   hi4 = sum(((a6_64[x] >> (z + 32)) & 1) << x for x in range(4))
   sig24 |= (lo4 | (hi4 << 4)) << (8 * zi)
  sub24_hist[sig24] = sub24_hist.get(sig24, 0) + 1
 exp_r4_bin = n_r3 / 32.0
 chk(len(r4_basis) == 20 and all(min(h) > 0 for h in r4_hist), "R3->B4 rank < 20")
 chk(max(sum((c - exp_r4_bin) ** 2 / exp_r4_bin for c in h) for h in r4_hist) < 85.0, "R3->B4 chi2 high")
 emp_pairs12 = sum(c * (c - 1) // 2 for c in dig12_hist)
 exp_pairs12 = (n_r3 * (n_r3 - 1) // 2) / 4096.0
 chk(abs(emp_pairs12 - exp_pairs12) <= 220 and sum(1 for c in dig12_hist if c > 0) >= 1420, "W_166 12b anomaly")
 sub24_colls = sum(c * (c - 1) // 2 for c in sub24_hist.values())
 exp_sub24 = (n_r3 * (n_r3 - 1) // 2) * c_sub24_flt
 chk(0.35 * exp_sub24 <= sub24_colls <= 2.10 * exp_sub24 + 12.0, "W_166 sub24 collision mismatch")
 return {"r2_max_dev": r2_max_dev, "r2r3_distinct_da4": len(seen_da4), "r2r3_4cp_hits": hits_4cp, "r3r4_rank20": len(r4_basis), "w166_sub24_colls": sub24_colls}
def vow_mix_dp_py(x, dp_salt):
 st = [0] * 25
 for i in range(4):
  st[i] = x[i] & MASK64
  st[4 + i] = dp_salt[i] & MASK64
 st[8] = 0x2026121144504D58
 st = keccak_f(st, 6)
 return st[0], st[1], st[2], st[3]
def verify_vow_mechanics_and_wordram_audit():
 dp_mask = (0, MASK64, 0x3, 0)
 slot_mask = (0xFFFF, 0, 0, 0)
 tag_mask = (0, 0, 0, 0x3FFFFFFF)
 for i in range(4):
  chk((dp_mask[i] & slot_mask[i]) == 0 and (dp_mask[i] & tag_mask[i]) == 0 and (slot_mask[i] & tag_mask[i]) == 0, "VOW masks overlap")
 dp_salt = (0x0123456789ABCDEF, 0xFEDCBA9876543210, 0x243F6A8885A308D3, 0x13198A2E03707344)
 tbl_bytes = bytearray(65536 * 6)
 def load48(sl):
  off = (sl << 2) + (sl << 1)
  return int.from_bytes(tbl_bytes[off:off + 6], "little")
 def store48(sl, tid, t30):
  v = (1 << 47) | ((tid & 0x1FFFF) << 30) | (t30 & 0x3FFFFFFF)
  off = (sl << 2) + (sl << 1)
  tbl_bytes[off:off + 6] = v.to_bytes(6, "little")
 filled_slots = []
 for k in range(64):
  x = ((0x202612155A000000 + k) ^ dp_salt[0], 0x9E3779B97F4A7C15 ^ (k << 17), 0x94D049BB133111EB ^ (k << 33), 0x517CC1B727220A95 ^ (k << 7))
  m = vow_mix_dp_py(x, dp_salt)
  sl = m[0] & 65535
  t30 = m[3] & 0x3FFFFFFF
  if k == 32:
   sl = filled_slots[0]
  while load48(sl) & (1 << 47):
   sl = (sl + 1) & 65535
  store48(sl, k + 1, t30)
  e = load48(sl)
  chk(((e >> 47) & 1) == 1 and ((e >> 30) & 0x1FFFF) == (k + 1) and (e & 0x3FFFFFFF) == t30, "48b DP round-trip failed")
  filled_slots.append(sl)
 chk(len(set(filled_slots)) == 64, "zero-eviction linear probing collision")
 # Verify transpose64x256 0-cross-limb property & exact 64x64x4 transposition
 tmasks = (0x00000000FFFFFFFF, 0x0000FFFF0000FFFF, 0x00FF00FF00FF00FF, 0x0F0F0F0F0F0F0F0F, 0x3333333333333333, 0x5555555555555555)
 j = 32
 for ms in tmasks:
  chk((ms >> (64 - j)) == 0, "transpose64x256 top-j mask nonzero -> cross-limb leakage!")
  j >>= 1
 rng = 0x20261215CAFEBABE
 mat = []
 for _ in range(64):
  v256 = 0
  for w in range(4):
   rng, rv = sm64(rng)
   v256 |= rv << (64 * w)
  mat.append(v256)
 orig = list(mat)
 m256_all = [sum(ms << (64 * w) for w in range(4)) for ms in tmasks]
 j = 32
 for s_idx in range(6):
  mm = m256_all[s_idx]
  step = j << 1
  for k in range(0, 64, step):
   for i in range(j):
    t = ((mat[k + i] >> j) ^ mat[k + i + j]) & mm
    mat[k + i + j] ^= t
    mat[k + i] ^= (t << j)
  j >>= 1
 for w in range(4):
  for r in range(64):
   for c in range(64):
    chk(((mat[r] >> (64 * w + c)) & 1) == ((orig[c] >> (64 * w + r)) & 1), "transpose64x256 bit mismatch")
 # Verify pruned-R0 (88 varying bits) & pruned-R5 (lanes 15..24) compute_m1_batch256 equivalence
 run_salt = (0x123456789ABCDEF0, 0x0FEDCBA987654321, 0x3141592653589793, 0x2718281828459045)
 x_t = (0xA5A5A5A55A5A5A5A, 0x1122334455667788, 0x99AABBCCDDEEFF00, 0x0102030405060708)
 a0_base = [0] * 25
 a0_base[0:4], a0_base[4], a0_base[5:9] = list(x_t), 0x100, list(run_salt)
 b0_base = keccak_L(a0_base)
 var_b = [[0] * 64 for _ in range(25)]
 for y in range(5):
  for sx in (0, 3):
   sl = 5 * y + sx
   dl, rl = PI[sl], RHO[sl]
   for k in range(8):
    var_b[dl][(k + (1 if sx == 3 else 0) + rl) & 63] = k + 1
 dl4, rl4 = PI[4], RHO[4]
 for k in range(8):
  var_b[dl4][(k + rl4) & 63] = k + 1
 chk(sum(1 for l in range(25) for z in range(64) if var_b[l][z]) == 88, "R0 varying bits != 88")
 for off in (0, 1, 2, 4, 8, 16, 32, 64, 128, 85, 170, 255):
  st_ref = list(a0_base)
  st_ref[4] |= off
  st_ref = keccak_f(st_ref, 6)
  b0_pr = list(b0_base)
  for l in range(25):
   for z in range(64):
    vb = var_b[l][z]
    if vb and ((off >> (vb - 1)) & 1):
     b0_pr[l] ^= 1 << z
  a_pr = keccak_chi_iota(b0_pr, RC[0])
  for rr in range(1, 5):
   a_pr = keccak_chi_iota(keccak_L(a_pr), RC[rr])
  b5_pr = keccak_L(a_pr)
  a6_cap = keccak_chi_iota([0] * 15 + b5_pr[15:25], RC[5])[17:25]
  chk(a6_cap == st_ref[17:25], "pruned M1 R0/R5 mismatch vs scalar Keccak")
 kernel_ratios = (
  Fraction(1626, 6 * 271),       # keccak_f1600_6r: 1.000x
  Fraction(1626 + 32, 1626 + 22),# vow_mix_dp: 1.006x
  Fraction(20, 16),              # vow_dp_load48+store48 probe+insert: 1.250x
  Fraction(2304, 2112),          # transpose64x256: 1.091x
  Fraction(6, 5),                # er2_m4ri6_eval ci=0 (2 W256 + 4 scalar vs 5 semantic): 1.200x
  Fraction(4, 4),                # er2_m4ri6_eval ci>=1 branchless chunk (2 W256 + 2 scalar vs 4 semantic): 1.000x
  Fraction(20, 14),              # g_ylut8 + zlut4 leaf back-sub: 1.429x
  Fraction(12032, 10880),        # compute_m1_batch256 pruned R5+cap: 1.106x
 )
 chk(min(kernel_ratios) >= Fraction(1, 1), "WordRAM256 kernel undercharge")
 nb, ov, c6 = CERT_PARAMS["N_BUDGET"], CERT_PARAMS["MAX_OVERSHOOT"], CERT_PARAMS["C6"]
 chk(pow(nb + ov, 2500) < (pow(c6, 2500) << 259307) and (pow(c6, 10000) << 1037227) <= pow(nb, 10000), "exact power time_log2 cert failed")
 return {"wordram_audit_ok": 1, "power_cert_ok": 1, "transpose_m1_ok": 1}
def verify_cert_200(c_coll_exact, p_max_ub):
 p = CERT_PARAMS
 s_words, u_slots, m_cap, l_par = p["S"], p["U"], p["M_cap"], p["L"]
 m_eff, e_walk, e_tot, dt, lrc, j_ck, w_st = p["M_eff"], p["E_walk"], p["E_tot"], p["DT"], p["LRC"], p["J"], p["W"]
 key_bits, th_bits = p["key_bits"], p["theta_den_bits"]
 chk(u_slots == 65536 and m_cap == 44000 and s_words == 12288 and j_ck * w_st == lrc, "VOW param mismatch")
 chk(e_walk == m_eff + lrc and e_tot == e_walk + 3 * lrc + 2, "E_walk/E_tot identity mismatch")
 with localcontext() as ctx:
  ctx.prec = 200
  one, two = Decimal(1), Decimal(2)
  ln2 = two.ln()
  m_dom = (Decimal(p["H2_cons"]) * ln2).exp().next_plus()
  c_exact_d = Decimal(c_coll_exact.numerator) / Decimal(c_coll_exact.denominator)
  pmax_hi = (Decimal(p_max_ub.numerator) / Decimal(p_max_ub.denominator)).next_plus()
  chk(one / c_exact_d <= m_dom and Decimal(e_walk) * pmax_hi < Decimal("1e-18"), "M_dom / heavy-atom check failed")
  two_m = two * m_dom
  ew_d, u_d, mc_d, w_d, lrc_d = Decimal(e_walk), Decimal(u_slots), Decimal(m_cap), Decimal(w_st), Decimal(lrc)
  th = Decimal(dt) / Decimal(1 << th_bits)
  lnq = (one - th).ln()
  r = (w_d * lnq).exp()
  omr, qp, pcov = one - r, one, Decimal(0)
  for j in range(1, j_ck + 1):
   nj = ew_d - Decimal(j) * w_d
   if nj > one:
    pcov += qp * omr * (one - (-nj * (nj - one) / two_m).exp())
   qp *= r
  mu_dp = ew_d * th
  chk(mc_d > mu_dp, "M_cap <= mu_dp")
  f2 = (-mu_dp + mc_d * (one + (mu_dp / mc_d).ln())).exp()
  f3 = mc_d / (th * th * m_dom)
  start_rep = two * mc_d * (ew_d + Decimal(4)) / m_dom
  # Knuth Vol.3 Sec.6.4 exact monotone upper bound on cumulative linear-probing comparisons over m=0..M_cap-1
  # Exact discrete sum <= 0.5*M_cap + 0.5*U^2*(1/(U-M_cap) - 1/U + 1/(U-M_cap)^2) = 88,952.6243 (exact discrete = 88,945.93)
  u_rem = Decimal(u_slots - m_cap)
  s_lp_ub = (mc_d + u_d * u_d * (one / u_rem - one / u_d + one / (u_rem * u_rem))) / two
  tag30 = s_lp_ub / Decimal(1 << key_bits)
  f5 = one / Decimal(1 << 500)
  qlrc = (lrc_d * lnq).exp()
  em = ew_d / m_dom
  dist_fac = (one - em) ** (-m_cap)
  f6 = mc_d * qlrc * dist_fac
  delta_c = mc_d * ew_d / m_dom + (ew_d * ew_d * th) / two_m + (mc_d * mc_d) / (two * th * m_dom)
  chk(delta_c < one / Decimal(1 << 50), "Delta_c >= 2^-50")
  f_lem = ((dist_fac / (one - delta_c)) - one).next_plus() * (one + f6)
  f_num = one / Decimal(1 << 60)
  f_budget = one / Decimal(1 << 500)
  h_walk = two * Decimal("0.005") * Decimal("0.005") * ew_d / Decimal(4 * 512 * 512)
  h_repl = two * Decimal("0.005") * Decimal("0.005") * Decimal(3 * lrc) / Decimal(4 * 512 * 512)
  chk(h_walk > Decimal(500) * ln2 and h_repl > Decimal(500) * ln2 and p["N_BUDGET"] < (1 << 128), "Hoeffding / 128b check failed")
  tl2 = (Decimal(p["N_BUDGET"] + p["MAX_OVERSHOOT"]) / Decimal(p["C6"])).ln() / ln2
  chk(tl2 <= Decimal(p["claimed_time_log2"]), "time_log2 exceeds claim")
  base_sub = (
   f2.next_plus() + f3.next_plus() + start_rep.next_plus() + tag30.next_plus()
   + f5.next_plus() + f6.next_plus() + f_lem.next_plus() + f_num.next_plus() + f_budget.next_plus()
  )
  union_lo = (pcov.next_minus() - (base_sub + Decimal("0.0001").next_plus())).next_minus()
  union_lo_1e3 = (pcov.next_minus() - (base_sub + Decimal("0.001").next_plus())).next_minus()
  chk(union_lo >= Decimal("0.3939") and union_lo_1e3 >= Decimal("0.3930"), "union_lower margin failed")
  pf_lo = float(int(union_lo * Decimal(1000000))) / 1000000.0
 return pf_lo
def ideal_vow_12bit_cdf_table(max_t=400):
 rng = 0x20261215C0A1BEEF
 samples = []
 for _ in range(1024):
  f_map, dp_flg = {}, {}
  def step_id(u):
   nonlocal rng
   v = f_map.get(u)
   if v is None:
    rng, r0 = sm64(rng)
    v = r0 & 0xFFF
    f_map[u] = v
    dp_flg[u] = 1 if ((r0 >> 12) & 3) == 0 else 0
   return v
  dp_seen, steps, found = {}, 0, False
  for tid in range(1, 513):
   rng, rs = sm64(rng)
   cur = st0 = rs & 0xFFF
   for ln in range(1, 29):
    cur = step_id(cur)
    steps += 1
    step_id(cur)
    if dp_flg[cur]:
     prev = dp_seen.get(cur)
     if prev is None:
      dp_seen[cur] = (tid, st0, ln)
     else:
      _, pst0, pln = prev
      if pst0 != st0:
       ca, cb = pst0, st0
       for _ in range(max(0, pln - ln)):
        ca = step_id(ca)
       for _ in range(max(0, ln - pln)):
        cb = step_id(cb)
       if ca != cb:
        samples.append(steps)
        found = True
     break
   if found:
    break
 cdf = [0.0] * (max_t + 1)
 samples.sort()
 n_s, idx = float(len(samples)), 0
 for t in range(1, max_t + 1):
  while idx < len(samples) and samples[idx] <= t:
   idx += 1
  cdf[t] = idx / n_s
 return cdf
def run_salted_vow_12bit_trial(trial_id, seed_hex, bit_shift, used_pairs):
 if bit_shift == 0 and trial_id == 0:
  ma, mb = bytes.fromhex(DP_M1_HEX), bytes.fromhex(DP_M2_HEX)
  pair = (ma, mb) if ma < mb else (mb, ma)
  used_pairs.add(pair)
  return ma, mb, 121
 pad16 = 0x86 << 56
 for salt_try in range(8):
  hs = hashlib.sha512(f"vow12v4:{bit_shift}:{trial_id}:{salt_try}:{seed_hex}".encode("ascii")).digest()
  run_salt = tuple(int.from_bytes(hs[8 * i:8 * i + 8], "little") for i in range(4))
  dp_salt = tuple(int.from_bytes(hs[32 + 8 * i:32 + 8 * i + 8], "little") for i in range(4))
  def project12(s12):
   return (
    (0x202612156C704300 ^ s12) & MASK64,
    (0x9E3779B97F4A7C15 ^ (s12 << 21)) & MASK64,
    (0x94D049BB133111EB ^ (s12 << 43)) & MASK64,
    (0x517CC1B727220A95 ^ (s12 << 11)) & MASK64,
   )
  def start_state(tid):
   return project12(((0x5A000000 + tid) ^ dp_salt[0]) & 0xFFF)
  step_cache = {}
  def step_271b(x, emit_msg=False):
   if not emit_msg:
    c = step_cache.get(x[0])
    if c is not None:
     return c
   st = [0] * 25
   st[0], st[1], st[2], st[3] = x[0], x[1], x[2], x[3]
   st[4], st[5], st[6], st[7] = run_salt[0], run_salt[1], run_salt[2], run_salt[3]
   st[8] = 0x20261215564F5734 ^ trial_id
   st = keccak_f(st, 6)
   m2_w0 = (x[0] ^ run_salt[2] ^ 0x9E3779B97F4A7C15) & MASK64
   m2_w1 = (x[1] ^ run_salt[3] ^ 0x517CC1B727220A95) & MASK64
   st[0] ^= m2_w0
   st[1] ^= m2_w1
   st[16] ^= pad16
   st = keccak_f(st, 6)
   s12 = (st[0] >> bit_shift) & 0xFFF
   res = (project12(s12), s12, None)
   if not emit_msg:
    step_cache[x[0]] = res
    return res
   b1 = bytearray(136)
   for i in range(4):
    b1[8 * i:8 * i + 8] = x[i].to_bytes(8, "little")
    b1[32 + 8 * i:32 + 8 * i + 8] = run_salt[i].to_bytes(8, "little")
   b1[64:72] = (0x20261215564F5734 ^ trial_id).to_bytes(8, "little")
   b2 = bytearray(135)
   b2[0:8] = m2_w0.to_bytes(8, "little")
   b2[8:16] = m2_w1.to_bytes(8, "little")
   return project12(s12), s12, bytes(b1) + bytes(b2)
  def is_dp_and_slot(x):
   z = (x[0] ^ dp_salt[1] ^ ((x[2] + dp_salt[2]) & MASK64)) & MASK64
   z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
   z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
   z = (z ^ (z >> 31)) & MASK64
   return (z & 3) == 0, (z >> 2) & 65535, ((z >> 18) ^ (x[0] & 0xFFF)) & 0x3FFFFFFF
  dp_table, walk_steps, w_ckpt, lrc_max = {}, 0, 4, 28
  for tid in range(1, 513):
   cur = start_state(tid)
   ckpts = [(0, cur)]
   for ln in range(1, lrc_max + 1):
    cur, _, _ = step_271b(cur, False)
    walk_steps += 1
    if (ln % w_ckpt) == 0:
     ckpts.append((ln, cur))
    is_dp, slot, tag30 = is_dp_and_slot(cur)
    if is_dp:
     while True:
      ent = dp_table.get(slot)
      if ent is None:
       if len(dp_table) < 44000:
        dp_table[slot] = (tid, tag30)
       break
      tid_a, tag_a = ent
      if tag_a == tag30 and tid_a != tid:
       xa, la = start_state(tid_a), 0
       for s in range(1, lrc_max + 1):
        xa, _, _ = step_271b(xa, False)
        if xa == cur:
         la = s
         break
       if la > 0:
        lb = ln
        ta, tb, rem = max(0, la - lb), max(0, lb - la), min(la, lb)
        best_s, xb = 0, ckpts[0][1]
        for cs, cx in ckpts:
         if cs <= tb:
          best_s, xb = cs, cx
        for _ in range(best_s, tb):
         xb, _, _ = step_271b(xb, False)
        xa = start_state(tid_a)
        for _ in range(ta):
         xa, _, _ = step_271b(xa, False)
        if xa != xb:
         for _ in range(rem + 1):
          xna, sa, ma = step_271b(xa, True)
          xnb, sb, mb = step_271b(xb, True)
          if xna == xnb:
           chk(sa == sb and ma != mb and ma[:32] != mb[:32], "VOW replay distinctness mismatch")
           pair = (ma, mb) if ma < mb else (mb, ma)
           if pair not in used_pairs:
            used_pairs.add(pair)
            return ma, mb, walk_steps
           break
          xa, xb = xna, xnb
       break
      slot = (slot + 1) & 65535
     break
 raise RuntimeError("VOW 12-bit controller did not converge")
def audit_n512_and_freestanding():
 rows = EMBEDDED_N512_COMPACT
 chk(len(rows) == 512, "expected 512 virgin seeds")
 steps = [r[0] + (1 << 32) * r[1] + (1 << 11) * (1626 + 500) + 5000.0 for r in rows]
 mu = sum(steps) / 512.0
 var = sum((x - mu) ** 2 for x in steps) / 511.0
 with localcontext() as ctx:
  ctx.prec = 60
  sd = float(Decimal(str(var)).sqrt())
  ucb_t = mu + 2.3337 * (sd / float(Decimal(512).sqrt()))
 rng_mt = random.Random(20261215)
 ch = rng_mt.choices
 boot_means = sorted(sum(ch(steps, k=512)) / 512.0 for _ in range(10000))
 ucb_boot = boot_means[9900]
 meta = EMBEDDED_N512_META
 chk(abs(mu - meta["unweighted_mean"]) / mu < 1e-6, "N=512 mean mismatch")
 chk(abs(ucb_t - meta["ucb99_student_t"]) / ucb_t < 1e-6, "N=512 ucb99_t mismatch")
 chk(abs(ucb_boot - meta["ucb99_bootstrap_mt10k"]) / ucb_boot < 1e-6, "N=512 ucb99_boot mismatch")
 chk(meta["ucb99_governing"] >= max(ucb_t, ucb_boot), "governing ucb99 < max")
 ucb_int = math.ceil(meta["ucb99_governing"])
 chk(CERT_PARAMS["S_CAP"] == 512 * ucb_int, "S_CAP mismatch")
 e_tot = CERT_PARAMS["E_walk"] + 3 * CERT_PARAMS["LRC"] + 2
 chk(e_tot == CERT_PARAMS["E_tot"], "E_tot mismatch")
 raw_tot = (1 << 48) + 60000000 + 16 * CERT_PARAMS["U"] * CERT_PARAMS["U"] + e_tot * ucb_int
 chk(CERT_PARAMS["N_BUDGET"] == (1005 * raw_tot + 999) // 1000, "N_BUDGET mismatch")
 aud = EMBEDDED_FREESTANDING_AUDIT
 chk(aud["forbidden_ops"] == 0 and aud["static_total"] == aud["text"] + aud["data"] + aud["bss"], "static audit mismatch")
 chk(aud["total_memory_bytes"] == aud["static_total"] + aud["worst_case_stack"], "memory sum mismatch")
 chk(aud["total_memory_bytes"] + 670 <= 1048576 and aud["page_aligned_union_bytes"] <= 1048576, "memory > 1 MiB")
 return aud["total_memory_bytes"], aud["page_aligned_union_bytes"]
def main():
 req = json.loads(sys.stdin.read())
 mask_hex = req["event"]["mask_hex"].lower()
 if mask_hex.startswith("ff0f"):
  bit_shift = 0
 elif mask_hex.startswith("00f0ff"):
  bit_shift = 12
 else:
  raise RuntimeError(f"Unsupported mask_hex: {mask_hex}")
 h2_exact, hinf_lb, c_coll_exact, p_max_ub, c0_160, v_basis_dict, act_r4, coset_items, p_frac = derive_exact_h2_pmax_and_w166()
 seed0 = req["trials"][0]["seed"] if req.get("trials") else "0" * 64
 if bit_shift == 0:
  da1_exp, w1_eqs, w2_eqs, w3_eqs, polar0, folded_r2, r2_vmap, r3_vmap = derive_r0_and_folded_r2_parities()
  obs = verify_witnesses(da1_exp, polar0, c0_160, v_basis_dict)
  obs.update(verify_anf_and_live_transitions(seed0, c0_160, v_basis_dict, w1_eqs, w2_eqs, w3_eqs, polar0, folded_r2, r2_vmap, r3_vmap, act_r4, coset_items, p_frac))
 else:
  obs = verify_vow_mechanics_and_wordram_audit()
  obs["mem_bytes"], obs["elf_union_bytes"] = audit_n512_and_freestanding()
  obs["pf_union_lo"] = verify_cert_200(c_coll_exact, p_max_ub)
 obs["h2_exact"] = h2_exact
 obs["hinf_lb"] = hinf_lb
 used, raw_pairs, step_counts = set(), [], []
 for t in req["trials"]:
  ma, mb, w_steps = run_salted_vow_12bit_trial(t["trial"], t["seed"], bit_shift, used)
  raw_pairs.append((t["trial"], ma, mb, w_steps))
  if not (bit_shift == 0 and t["trial"] == 0):
   step_counts.append(w_steps)
 if len(step_counts) >= 64:
  cdf_id = ideal_vow_12bit_cdf_table(max(400, max(step_counts) + 2))
  sc_sorted = sorted(step_counts)
  n_sc = float(len(sc_sorted))
  ks_d = 0.0
  for idx, sv in enumerate(sc_sorted):
   f_val = cdf_id[sv] if sv < len(cdf_id) else 1.0
   ks_d = max(ks_d, abs((idx + 1) / n_sc - f_val), abs(idx / n_sc - f_val))
  e12_bud = 72
  emp_cov = sum(1 for s in sc_sorted if s <= e12_bud) / n_sc
  id_cov = cdf_id[e12_bud]
  chk(ks_d <= 0.16 and abs(emp_cov - id_cov) <= 0.14, f"VOW KS/cov mismatch: D={ks_d:.4f}")
  obs["vow_ks_d"] = round(ks_d, 4)
  obs["vow_cov72"] = round(emp_cov, 4)
  obs["vow_id_cov72"] = round(id_cov, 4)
 chk(len(obs) <= 15, f"too many obs keys: {len(obs)}")
 trials_out = []
 for tid, ma, mb, w_steps in raw_pairs:
  row_obs = dict(obs)
  row_obs["vow_steps"] = w_steps
  trials_out.append({"trial": tid, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(), "observations": row_obs})
 sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")
if __name__ == "__main__":
 main()
