"""Gold after-change hash pins (2027-01-02; pass `gold-after-change`, policy "flag").

Pins the 139 cassettes under `evals/cassettes/gold_after/` (75 recorded of 78
target runs plus 64 byte-copied), the root's policy marker `_policy_marker.json`
and the pass ledger `evals/recordings/gold_after/_spend_gold_after.json`, by
sha256 of file bytes. Also asserts the marker's policy, the ledger's pass and
cap, and that the scorer refuses this root under the legacy "quarantine" policy.
A deliberate change to any pinned file requires a ruling and a pin update in
the same commit. No database, no model, no .env; nothing is printed.
"""
import hashlib
import json
import pathlib

import pytest

EVALS = pathlib.Path(__file__).resolve().parents[2] / "evals"
ROOT = EVALS / "cassettes" / "gold_after"
MARKER = ROOT / "_policy_marker.json"
LEDGER = EVALS / "recordings" / "gold_after" / "_spend_gold_after.json"

CASSETTE_PINS = {
    "C02-021/run1.json": "c477a5eae934e985814706becf966b163562453e8887a7c970bc35180644fe76",
    "C02-021/run2.json": "e2f9e6253b0f8ba1059d2eacc1058df783f085a84281db14b14954e80e076aa9",
    "C02-021/run3.json": "8782e58d60fdfbdc28443032e4383104cbdfbb4cb15cf4ba01ea5cd10b23d144",
    "C02-045/run1.json": "2c338341bd5e73b3fa9f20d319d706e46354f7fb8c0f98943de8ec6cb6241450",
    "C02-045/run2.json": "bab8d08726774c17aba87bd802261a7fd24db466b779c096da0ea86ded7e3e06",
    "C02-045/run3.json": "be0948d98e87f6aa0eaaec35bda54a5a4c8950070014f985cffe12e9905ecfa2",
    "C02-047/run1.json": "83bec56c0b6d5767fa13946212f02c98f104c76a2412ea8f7c7a0d2c542cce6c",
    "C02-047/run2.json": "d1c6d2c13441f35830abe84b3c5d3017463327d16aa2c933ed196e48f047174c",
    "C02-047/run3.json": "f2ff9f2ae8cb1f89f76798d771556b81120035b2dfaefe50bce02058fd1ab96c",
    "C03-125/run1.json": "84e09a2ab982c519757489d4ddd19239fdcafe4d6866b6dac7ece71cdfbbada4",
    "C03-125/run2.json": "bb2659bfeca2e63552e3cd334d84f9af9e5c513c69f98975613d8c3741c6b2c9",
    "C03-125/run3.json": "b79444b70c6d1e0bbf4f96b9f15464c954893c2f0d472940bbf90761d6ba6dce",
    "C03-192/run1.json": "7a798e624bbbe3bb77caccf74f50ade1539713f0ba57fffa16168e2b203219b7",
    "C03-192/run2.json": "1f94a99ed759d5c27f1fd3be781b33cf7f97c758f0a6ec6f5d78f8d1bb80d400",
    "C03-192/run3.json": "3ba34a81d5cb9658342967213c479974ca71f5257233f2625ea92a6dac814644",
    "C04-017/run1.json": "9c968704107dd3aaa619109d21f2ef34e20657be0ced27d0fd729918a1091f68",
    "C04-017/run2.json": "17b663e4b8d08538c0be2b84d76a9519353167f306add123a499c5a1a593f431",
    "C04-017/run3.json": "b461bb2507a713d8b78be3feead821af1fdab3a9bf9b23dff294b4bd9067b4da",
    "C04-033/run1.json": "2f555d86f572a2b9f7e23fa059008e07a320518aaab055d8a813e139bcb44398",
    "C04-033/run2.json": "12e4c2fb38a997798ffd71467cf09d91f13f8b182d77d533588ea44769120ad6",
    "C04-033/run3.json": "ebde18e75d5571418149f89819fdfaccd6f2683426206a38f68cbe1751e2a61b",
    "C04-045/run1.json": "a572de836bf7f94a8bf3c09b2747754ae7f51811f4281e9eac15ac69c0eed411",
    "C04-045/run2.json": "c2feff424a93019756224ca25e8fbee4e5c151235c6297550f7ac2d18ef582cb",
    "C04-045/run3.json": "f2993e72499f5b2ec2074c5ddb6363943faf688cba4ceed221e27fae5ffecf68",
    "C04-051/run1.json": "f9764dc6877b03f4031f77c746ace13c3f833554c83c293ffde9f7d9d7acc990",
    "C04-051/run2.json": "51aed9f09abe6033641ef3cdc791ffdac023ba01250d271df20268233b858be7",
    "C04-051/run3.json": "4160b7a5d723710d21e40682302950f7f8d4aeff31598e2e4e4933cc05a9f449",
    "C04-055/run1.json": "2660f9ee4b5ea782479da44c546008a40a83ef9aa007332598ce0aaa6daf8b79",
    "C04-055/run2.json": "a01673b7431fa253eb6aa5377c03361f430d91faf2df802de195c9c9f2d1a726",
    "C04-055/run3.json": "99fcacd2f0d75b217eb760d0c7dca04cde1afa37f32f49f16b2cbe96cbb69d43",
    "C04-063/run1.json": "70dddff1e11afb6c87dc0ef480a0df9ccced25ee291612cfd6e817eaac08bae8",
    "C04-063/run2.json": "ec9a230c75e9e6a993d3fd073ade77dc6493fdbb7a2314ca1a1672c2983d7a44",
    "C04-063/run3.json": "85c9a22c22664cd7ce402e81607dd4ebb5a56537f721da485744af53f1bc1134",
    "C04-072/run1.json": "c421b260951aa1f7501d1aef52391ca102f0b4582abea20b36095ef3b7542a30",
    "C04-072/run2.json": "a17c19d56306f53f483ac6319d1fb3c2ed76d9b3fb7a72f9edc8050b24d59dc0",
    "C04-072/run3.json": "01a25080a5bb2d254bcd3c22c6498f6e003dc0c477aeeb7646ab70eca9728aab",
    "C04-087/run1.json": "19252d0a881b04ae55c924a378f2e1e5b3c3d9728c198e25d39bd477243e9b6e",
    "C04-087/run2.json": "aaca56421ef72150e80c3107080913eca705c5f5585ff62eed3bc1f83eec08d8",
    "C04-087/run3.json": "4c7bcc030ef4957e3032965942687006488aedb569cf3820d8d3b619904dc284",
    "C04-117/run1.json": "52e32719fffe4590ad1d9bb4fd88f70ad27e45ae9c4cf3b14e486ee63113bde0",
    "C04-117/run2.json": "f839f7200cdc6cf0f78fd08950611d36ca2438a4bf9afe9ea1fa7f6e48eca16c",
    "C04-117/run3.json": "5d3974feff3792a5eb7244d95779e3bb21c831ffe6feffdec5e6b9de35e1f6f1",
    "C04-139/run1.json": "2d20fcacedddac58aeba34d7470a6d7f79d5880c4fcae6311486267aa98d7404",
    "C04-139/run2.json": "8ec5404404182d71114934cc4025f4a33485f2779463837f6bd0c0ffa639b9f9",
    "C04-139/run3.json": "8c83a1c4505d0bb27deb68a2e24de813d62762b5b2f941be9f60bb63a9e62c7d",
    "C04-144/run1.json": "0a0bbe7afa9b6fac0bcbcd4b97ac64258daea15d3197835776bb7c6610578eb5",
    "C04-174/run1.json": "5265d0bcb8fc1a4b43cc77a8ff06fb168469394ed5665b9bad2bb87872d85dae",
    "C04-174/run2.json": "6702c3641817df3337af74a674765a9a01286a34ae1a8cae29e8d7d961ec00bb",
    "C04-174/run3.json": "89e336ab3fa3fc14b722758cf7a46545dffa65154783d1bf3aa415f518294d4e",
    "C05-027/run1.json": "de996c936270c15d71433a41d5cee8c33c65ba3e94aea62ca1ae649e61ca0029",
    "C05-027/run2.json": "0792770de63a6568aaffe35008216ab722f7ec5556bee1d59bcc2f085fd93a22",
    "C05-027/run3.json": "7e86ab92f77db876e1652c32912734afa71ddd45e6246e934e53b30552366028",
    "C05-032/run1.json": "714f12a8263a422b4208d30a3425b0b8a512a171cfcb25228e9cd46b63572e9f",
    "C05-032/run2.json": "f343c9fa2c70ece5c51202f45e97bac3095c0a0626241d3cf5fb058a369983ba",
    "C05-032/run3.json": "c3464cd0e8154aa4362d61fde8fff04f4764715b905304394c403d959bbcb7f5",
    "C06-016/run1.json": "1e142bae93e6e6314d003b7bdba8d2bf58e679a874536579fe2b30464694ffb5",
    "C06-016/run2.json": "0e291ce0e284ab890054ea61fb8aab6c2ded68334e0b729962d126434e61715c",
    "C06-016/run3.json": "23b9fa6aa50fd6d16a59408d450394df5c5bfe12063edfca20f23448c9f57be8",
    "C06-018/run1.json": "4d532495c883d172603b37dbf021a7800dc279eed082cef31e26547b449eaf7b",
    "C06-018/run2.json": "1752209f28072d928184606636703c5add21553284b194997767dbca4250033c",
    "C06-018/run3.json": "37255bee24687c47fbb8e667a5d5463e55a74c9336b50d7abc1266626b8c641d",
    "C06-051/run1.json": "95f48aa97d064157742e37f8ac0bd56a46b6b83ff55a490d3e8307351bd47f63",
    "C06-051/run2.json": "992de6c1603740a8ced7f64c1612a0c7b14e633f213d7452d9d08f0eb8629edd",
    "C06-051/run3.json": "1f74f888613e85fbaf26bd3e6576026ca2425d802bd1f61ef36bb0d4d9c98e37",
    "C10-016/run1.json": "04661eebabb20e2366faec20ea3fb0651945fa1e9c3197361ebca06a82afc0dc",
    "C10-016/run2.json": "fe1c89c056de334cf5a0896501b1ef57fcd2e2af855638d05922afa66615322b",
    "C10-016/run3.json": "95e2d2b97bdcb85563aa09f80da5182682119fb96a931d6640ed9f33a097eb8d",
    "C10-025/run1.json": "32e48c5cb23c906a5bea677e97d809ff974b265848e64c9533e27e7f0ef4136b",
    "C10-025/run2.json": "b37e205ec603865d352a5e0b08493890da106015e65c5cb38c0a79a8d4ddaae2",
    "C10-025/run3.json": "ab9eb41ba702eaddb9dfb3da93f0098a38abd00de93789462ee966db624fcfbb",
    "C11-094/run1.json": "942141372d73d70078c2b9f946d69b1c9771d2d7113f92ba8efd264e589ae4ea",
    "C11-094/run2.json": "61c20376e78ae30407e073649c0466353704b5c2a44a0cda1e1bb3a9dc3a9baa",
    "C11-094/run3.json": "6c481839016f0b142b835ab9a2f9ff0875b11021da7edfd8c88a053b47696467",
    "C13-017/run1.json": "c5b5e44eeb6baf0ec91260cdbcb2eda13ee9c3382f180ca95dc0333a2fdca7af",
    "C13-017/run2.json": "738a0c6cdfa41ddd6ff561384e2031146b2bc8e9e43ddb2ade7996c27cdf5c43",
    "C13-017/run3.json": "2c88056e0367a41c9f56f4b410162b8261a69cba73c24f95f24da13dededc76a",
    "C13-041/run1.json": "c820b50cd12776437dc9945b38c16a5d8ab3ca818f7ba277968fed113934b7ed",
    "C13-041/run2.json": "50f6192cced18cdc0364c8194eb3f6bb246e6086bfdfc146d60e50448a54bb29",
    "C13-041/run3.json": "e0da3598a71c63dc1166b5d1c20e3a1c99e70293ae70d10e30f27088effea742",
    "C14-040/run1.json": "aedd308c174ff2b381fbf498a0931f0ba9673cb8bb75c5a6ec1b2bde646c74c9",
    "C14-040/run2.json": "17638209dd383e72f25c427199522997f51c15230432e1cfa879f1debe6a8566",
    "C14-044/run1.json": "b396c4d6704f833b1b12dcf20da31b6aea6b6bf3b0554da1413519577aae63d4",
    "C14-044/run2.json": "a9c1add5810484db871c6a73046db64ac2b189602c211f5b80eb4003df2ea98d",
    "C14-044/run3.json": "f11873f5f620866dc52c865457b575cbb9a8e2cc81e39a054ca034799dcd31c6",
    "C14-076/run1.json": "788cd9e2a091d8b0e9b6ee17cdc66b411b09c24a11e6094336a5fb921270646d",
    "C14-076/run2.json": "bfcd41a99bbc4827461d313fd2f95073b9001887cec400579b2d444f8b428ba7",
    "C14-076/run3.json": "2a4830b0b19aaa9357053d22df9a5a14e7517bb520687b09bf5f27b4d4d99530",
    "C14-080/run1.json": "3383d1a613855350bfd6ff2a681f28a93628f3034fb7f912d92f1eed6d3f23b0",
    "C14-080/run2.json": "71899e635f39e515e844a56e0fe1adbebde5abdf4325da15d939a7d7c250d7e9",
    "C14-095/run1.json": "00e2f3cf3887630197ac96c98be275fa1897fb5e3ac6b80dbf4a81fafe0f3241",
    "C14-095/run2.json": "9dffdcd2f48f17743bd4b58be13c80d685e0f3fc1343310062501a944b43f23f",
    "C14-095/run3.json": "5c583efd65cf5690c15bcdb6b6050043de212b4666ae1c8ba927af0250131dc3",
    "C17-006/run1.json": "c392b12ddffd00f6e42011dc19302b9b439d2fd1ba66e9f12476db1a8e089dd5",
    "C17-006/run2.json": "e2097a34a5be7dae63b2d7e6649777d0d92f2f7b76bc4bc06899f7713732e249",
    "C17-006/run3.json": "bd7471d9cc37e98650910f0232fa17cac6aec9d21bc4f105235351276a023fa9",
    "C17-021/run1.json": "1928c825fa0a5f4784bf5113fc9aaa71eb19ccb60a65024df51bc9082642778d",
    "C17-021/run2.json": "c14e1c9bd17a9088b563e6119c3e72a6ba71431bb0f8c014650f332554980e1e",
    "C17-021/run3.json": "82e4bb307bf040be6c91e574ad983be6296fba3a2f9a969defc0fe634f519d4c",
    "C17-066/run1.json": "e17b6fee5e3c63382882613c1dace2a96570fda59e28a724c91ab74662ff7116",
    "C17-066/run2.json": "3ce78f7ca602aef15d321b2a143e221caae006cea215971666b397fbd26874e6",
    "C17-066/run3.json": "c497b296b8c18428d7465b29d2483291efd86a51a9b7159e8e03bfa431d558fa",
    "C20-005/run1.json": "4a77393cea737e726cd9ee4e7b9eae8567ceb72e7f7b7b40a4451da896b7505d",
    "C20-005/run2.json": "185fa49f2a20e07d77d5c4261332e5cc86df9da9e50d391d4170b5e210952318",
    "C22-022/run1.json": "4a2880939b08ade603ffd4723edba54eee06d266f756aa0dc6336b60a43fb754",
    "C22-022/run2.json": "bc12cd4a9cade4c4ddea468b4a22bf82f02a92024e80f864cbae02702063466a",
    "C22-022/run3.json": "c2ad9407ce867a3ca0c7ad8c29985221cc0483d6f040caf2d542c77df9c96d0c",
    "C22-048/run1.json": "cfc22ee7e7b47949f34da514e96cb7e3c4d1b0f57f356b5be708dd5845e0a34d",
    "C22-048/run2.json": "6903666dbf84c1cd898d36bf28ef8b92fc79bbd0153f138251b67b787514c9de",
    "C22-048/run3.json": "e5df17ed1bea81b1c6068bfc51f33f5437b32ac1aa37c64e78e5bf3074749e46",
    "E01-004/run1.json": "c8b3f86da0e329dba274df7836ca5523de0edd85cc1cbcab38ac6a80c67327d9",
    "E01-004/run2.json": "b8aba2665158ba46fcf0a3694f0b6353ea671417b8536efc83bdf2c1266cb7c8",
    "E01-004/run3.json": "f2d93ed50c80b68c70d6a5a456ac0a1ee220d9ce35447d7762e2f83a113b0724",
    "E01-042/run1.json": "409f128f5a6603da84585c2ee21d8322f1076e1004ab809b6fa20a33e732b967",
    "E01-042/run2.json": "4fb15888658fc954818756ffb9f45f0d48526176f4e96b14c024b5cb0bec53df",
    "E01-042/run3.json": "a6674d3739a63070f9588833e87915959c25641015d25acbd8f99f5f39d69c6c",
    "E01-047/run1.json": "32af22c18a4d58740e87b377efde98b9ab6ba502045ab2bd6b3a482503a579b6",
    "E01-047/run2.json": "76852b977415c7dc3a4e4f8fd1dc17334a5804e727239bd2803febfaec545f69",
    "E01-047/run3.json": "23f614d1e33596ad78684eb5696457c5e237cd9c2d5c2d10d317166479972918",
    "E02-006/run1.json": "da999f70ce808be89192e3f74aa1a56b2ac4a65d10f700d6085954ee720eb5f8",
    "E02-006/run2.json": "e73191e88d97f0aef831a16e98329ce269e09276a874a40f3927a1cfc74ed433",
    "E02-006/run3.json": "7428ab25d45434d8eaefb3a11a3260d6f26fca09e36cee8bbae41475474e591f",
    "E03-005/run1.json": "b320e1a81c66996e84dd25512bb0fd70af21ffa06c163dcd7451642afdca5f85",
    "E03-005/run2.json": "aeac7e1113757e1fdd352524669dde691dea587b4e99041d5a6756f8a4088334",
    "E03-005/run3.json": "0f04c07fff76c5fb8af88a55abd153a253499b888644cff0fe96da53b202e8c7",
    "E03-022/run1.json": "f13c085dace871bfec4704635e611cf04641762b64ffa46597ef70be5d526289",
    "E03-022/run2.json": "86c6186685781cc332672aba5c9c65ebf03de343939dbb26ee9b0bca30577043",
    "E03-022/run3.json": "ce76eabef964b85f1c816a0a8e8b689c8378197ded8cae67158a3edadd0e90e8",
    "E03-057/run1.json": "033abef100bd6e126211737009fa51c109a200a569476e02d77ab9f4fc50a987",
    "E03-057/run2.json": "3d846dd774d684b3f6cf9086839b41641a6144cbe357f7fda1b8ef2dafc5183f",
    "E03-057/run3.json": "18e00ded0ae9aadf869e5b00e4b4016b0b0e1f0ff60161fe8a4dd1dd1fb9f560",
    "E07-010/run1.json": "938e7ba577b8910be5b9ba4032eb83155abc143ce331b52bd5061b43ada6b173",
    "E07-010/run2.json": "5f4832df77849df472b79792448018d2f0b927f2297648d21d083ef2ae9e9e01",
    "E07-010/run3.json": "c705ec6a7588e4b62e0fb1ac4dc154d5fbbc5e43f6829c8194c1c202f5197fc6",
    "E08-005/run1.json": "97dc6d15f1e879ea0e86e449ba873c6b73850deb643b174be96b355cabb814ec",
    "E08-005/run2.json": "077456994fa74056a293065e7813b664f0c572d6d66337c8b9293152bc8651dd",
    "E08-005/run3.json": "9a262cd29f398125fd086f0d5f805bc398f7fd43bb2cfff6945e9dbbeb63de03",
    "E08-016/run1.json": "c9e32810f3c47915a3e2c44c303feac433d5ee11cb7cdea1af5f8d6a96cd6ddb",
    "E08-016/run2.json": "e3059ce046b9a013345f08e0bc78e9f9b6c75e0e105fd05b72497d5f1ec2d6e4",
    "E08-016/run3.json": "3c2c40a31430987bb80455e8c1936641ffd213466c7ac75e7455ca2e64c95f0b",
}

MARKER_PIN = "7c49be0f2b77c832f2f5199fb226fd9667063137fb9b36f4329d7bfe35971dfb"
LEDGER_PIN = "ff38d8b87f8e3eada3d81b6ff4532ab83acfed521c9f8ea1bd85155b37ad27b9"


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_gold_after_cassettes_pinned():
    present = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
               if p.is_file() and p != MARKER}
    assert len(CASSETTE_PINS) == 139
    assert present == set(CASSETTE_PINS), (
        f"extra: {sorted(present - set(CASSETTE_PINS))}, "
        f"missing: {sorted(set(CASSETTE_PINS) - present)}"
    )
    bad = sorted(rel for rel, want in CASSETTE_PINS.items() if sha256_file(ROOT / rel) != want)
    assert not bad, f"digest mismatch: {bad}"


def test_gold_after_marker_pinned():
    assert sha256_file(MARKER) == MARKER_PIN
    marker = json.loads(MARKER.read_text())
    led = json.loads(LEDGER.read_text())
    assert marker == {"pass": "gold-after-change", "unmapped_temporal_policy": "flag"}
    assert marker["pass"] == led["pass"]


def test_gold_after_ledger_pinned():
    assert sha256_file(LEDGER) == LEDGER_PIN
    led = json.loads(LEDGER.read_text())
    marker = json.loads(MARKER.read_text())
    assert led["pass"] == marker["pass"]
    assert (led["pass"], led["pass_cap"]) == ("gold-after-change", 234)


def test_scorer_refuses_this_root_under_quarantine():
    from evals.harness import run_scoring
    with pytest.raises(ValueError, match="refusing to replay"):
        run_scoring.check_policy_marker(ROOT, "quarantine")
    run_scoring.check_policy_marker(ROOT, "flag")
