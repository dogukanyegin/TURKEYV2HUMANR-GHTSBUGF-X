#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Türkiye 2.0 — Kurumsal Hata Düzeltmeleri ve Yama Notları
# Yazar: Doğukan Yegin | Sürüm: 2.0.0
# Tek dosyalık hicivsel reform simülasyonu. Gerçek kurumlara bağlanmaz.
"""Python 3.8+; yalnızca standart kütüphane. Özgün makale dosyanın sonundadır."""

import argparse
import json
import sqlite3
import unittest
from dataclasses import dataclass, field

CONFIG = json.loads(r'''
{
  "system": "Türkiye",
  "version": "2.0.0",
  "status": "proposed_reform",
  "governance": {
    "rule_of_law": true,
    "meritocracy": true,
    "accountability": true,
    "transparency": true,
    "nepotism": false,
    "political_favoritism": false,
    "unconditional_loyalty": false
  },
  "citizen_rights": {
    "freedom_of_expression": true,
    "individual_autonomy": true,
    "freedom_of_conscience": true,
    "freedom_of_criticism": true,
    "equal_citizenship": true,
    "mandatory_patriotism": false
  },
  "disability_rights": {
    "equal_opportunity": true,
    "adult_autonomy": true,
    "accessibility": true,
    "infantilization": false,
    "paternalism": false,
    "ableism": false,
    "inspiration_porn": false
  },
  "society": {
    "bullying": false,
    "harassment": false,
    "forced_conformity": false,
    "respect_for_consent": true,
    "respect_for_privacy": true
  },
  "media": {
    "fact_checking": true,
    "source_verification": true,
    "editorial_accountability": true,
    "sensationalism": false
  }
}
''')

MIGRATION_SQL = r'''
BEGIN;

UPDATE institutional_policies
SET enabled = FALSE
WHERE policy_name IN (
    'nepotism',
    'political_favoritism',
    'institutional_discrimination',
    'mandatory_loyalty',
    'adult_infantilization',
    'forced_social_conformity'
);

UPDATE institutional_policies
SET enabled = TRUE
WHERE policy_name IN (
    'meritocracy',
    'rule_of_law',
    'equal_citizenship',
    'individual_autonomy',
    'accountability',
    'freedom_of_expression',
    'accessibility'
);

COMMIT;
'''

TEST_CONSOLE = r'''
[ PENDING ] Hukukun üstünlüğü
[ PENDING ] Liyakat sistemi
[ PENDING ] Kurumsal hesap verebilirlik
[ PENDING ] Yetişkin özerkliği
[ PENDING ] Ayrımcılığın önlenmesi
[ PENDING ] Basın etiği
[ PENDING ] Eleştiri özgürlüğü
[ PENDING ] Bireysel tercih özgürlüğü

Deployment status: Awaiting institutional reform
'''

PULL_REQUEST = r'''
Repository: Türkiye / Institutional-Reform
Pull Request: #2026
Title: Türkiye 2.0 — Institutional Refactoring
Author: Doğukan Yegin
Status: Open
Base: main
Compare: reform/turkiye-v2

Proposed changes:
+ Kurumsal kayırmacılığın kaldırılması
+ Liyakat mekanizmasının yeniden yapılandırılması
+ Yetişkin özerkliğinin korunması
+ Bürokratik hesap verebilirliğin güçlendirilmesi
+ Toplumsal zorbalığın normalleştirilmesine son verilmesi
+ İfade ve eleştiri özgürlüğünün korunması

Reviewers:
600 milletvekili, ilgili bakanlıklar,
Cumhurbaşkanlığı, TİHEK ve kamu kurumları.

Review status: Awaiting review
'''

GIT_HISTORY = r'''
feat: introduce merit-based public administration

fix: remove institutional discrimination

fix: prevent infantilization of disabled adults

security: protect individual autonomy

refactor: improve bureaucratic accountability

fix: prevent political double standards

feat: implement equal citizenship

fix: remove forced ideological conformity

docs: publish institutional reform manifesto

release: Türkiye 2.0.0
'''

CHANGELOG = r'''
# CHANGELOG

## [2.0.0] - Proposed Release

### Added
- Individual autonomy
- Institutional accountability
- Transparent recruitment
- Equal citizenship
- Freedom of criticism
- Evidence-based public policy

### Fixed
- Institutional discrimination
- Political double standards
- Bureaucratic inefficiency
- Social normalization of bullying
- Disability-related paternalism

### Removed
- Nepotism
- Mandatory ideological loyalty
- Forced social conformity
- Inspiration porn
- Political favoritism

### Security
- Strengthened protection of individual rights
- Improved personal privacy
- Enhanced institutional oversight

### Known Issues
- Resistance to institutional reform
- Legacy bureaucratic structures
- Lack of effective accountability

### Deployment
- Pending
'''

@dataclass(frozen=True)
class Candidate:
    name: str
    technical_competence: float
    professional_experience: float
    verified_achievements: float
    job_relevant_education: float


def evaluate_candidate(candidate):
    """Örnek ağırlıklar; gerçek işe alım kararı üretmez."""
    scores = (candidate.technical_competence, candidate.professional_experience,
              candidate.verified_achievements, candidate.job_relevant_education)
    if not all(0 <= score <= 100 for score in scores):
        raise ValueError("Puanlar 0–100 arasında olmalıdır.")
    return sum(score * weight for score, weight in zip(scores, (0.4, 0.3, 0.2, 0.1)))


def recruit(candidates):
    return sorted(candidates, key=evaluate_candidate, reverse=True)


def process_citizen_application(application):
    """Gerçek idari karar değil; gerekçeli inceleme için örnek kayıt."""
    return {
        "application_id": application["id"],
        "subject": application["subject"],
        "decision": "pending_review",
        "reasoning": "Kanıtlar ve hukuki dayanak yetkili incelemeyi bekliyor.",
        "legal_basis": None,
        "appeal_information": None,
        "accountability": True,
        "resolved": False,
    }


@dataclass
class AdultCitizen:
    name: str
    autonomy: bool = True
    equal_rights: bool = True
    personal_preferences: dict = field(default_factory=dict)

    def make_decision(self, subject, decision):
        self.personal_preferences[subject] = decision
        return {"subject": subject, "decision": decision, "owner": self.name}


def evaluate_professional_achievement(achievement):
    return {key: achievement[key] for key in ("competence", "effort", "quality", "results")}


def ai_response_policy(request, safety_conflict=False):
    """Yanıt politikası örneği; gerçek yapay zekâ veya güvenlik sınıflandırıcısı değildir."""
    return {
        "request": request,
        "action": "explain_boundary" if safety_conflict else "respond_to_request",
        "respect_user_autonomy": True,
        "unsolicited_psychology": False,
        "unsolicited_medical_advice": False,
        "invented_intentions": False,
        "ideological_manipulation": False,
        "unnecessary_paternalism": False,
    }


def simulate_migration():
    """SQL yamasını yalnızca geçici, bellek içi SQLite veritabanında çalıştırır."""
    disabled = ("nepotism", "political_favoritism", "institutional_discrimination",
                "mandatory_loyalty", "adult_infantilization", "forced_social_conformity")
    enabled = ("meritocracy", "rule_of_law", "equal_citizenship", "individual_autonomy",
               "accountability", "freedom_of_expression", "accessibility")
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE institutional_policies (policy_name TEXT PRIMARY KEY, enabled BOOLEAN NOT NULL)")
        db.executemany("INSERT INTO institutional_policies VALUES (?, ?)",
                       [(name, 1) for name in disabled] + [(name, 0) for name in enabled])
        db.commit()
        db.executescript(MIGRATION_SQL)
        return {name: bool(value) for name, value in db.execute("SELECT * FROM institutional_policies ORDER BY policy_name")}


class ReformModelTests(unittest.TestCase):
    def test_equal_citizenship(self):
        self.assertTrue(CONFIG["citizen_rights"]["equal_citizenship"])

    def test_freedom_of_criticism(self):
        self.assertTrue(CONFIG["citizen_rights"]["freedom_of_criticism"])

    def test_meritocracy(self):
        self.assertFalse(CONFIG["governance"]["nepotism"])
        self.assertGreater(evaluate_candidate(Candidate("A", 90, 90, 90, 90)),
                           evaluate_candidate(Candidate("B", 50, 50, 50, 50)))

    def test_adult_autonomy(self):
        person = AdultCitizen("Örnek vatandaş")
        person.make_decision("career", "Software development")
        self.assertTrue(person.autonomy)
        self.assertEqual(person.personal_preferences["career"], "Software development")

    def test_media_ethics(self):
        self.assertTrue(CONFIG["media"]["source_verification"])
        self.assertFalse(CONFIG["media"]["sensationalism"])

    def test_accountability(self):
        result = process_citizen_application({"id": "DEMO-01", "subject": "Reform"})
        self.assertTrue(result["accountability"])
        self.assertFalse(result["resolved"])

    def test_migration(self):
        result = simulate_migration()
        self.assertFalse(result["nepotism"])
        self.assertTrue(result["rule_of_law"])
        self.assertTrue(result["accessibility"])

    def test_ai_policy(self):
        self.assertEqual(ai_response_policy("Örnek talep")["action"], "respond_to_request")
        self.assertEqual(ai_response_policy("Örnek talep", True)["action"], "explain_boundary")


def main():
    parser = argparse.ArgumentParser(description="Türkiye 2.0 — Temsili reform modeli")
    parser.add_argument("--article", action="store_true", help="Özgün blog metnini göster")
    parser.add_argument("--test", action="store_true", help="Yerel model testlerini çalıştır")
    parser.add_argument("--config", action="store_true", help="Önerilen yapılandırmayı göster")
    parser.add_argument("--changelog", action="store_true", help="Yama notlarını göster")
    args = parser.parse_args()
    if args.test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ReformModelTests)
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    if args.article:
        print(ORIGINAL_ARTICLE, end="")
    elif args.config:
        print(json.dumps(CONFIG, ensure_ascii=False, indent=2))
    elif args.changelog:
        print(CHANGELOG.strip())
    else:
        print("Türkiye 2.0 | Doğukan Yegin | Temsili reform modeli")
        print(PULL_REQUEST.strip())
        print(TEST_CONSOLE.strip())
        print("\nYerel SQL simülasyonu:")
        print(json.dumps(simulate_migration(), ensure_ascii=False, indent=2))
        print("\nGerçek kurumlarda değişiklik yapılmadı.")
    return 0


# Özgün TXT içeriği, tüm bölümleri ve imzasıyla aynen korunmuştur.
ORIGINAL_ARTICLE = r'''TÜRKİYE 2.0 — KURUMSAL HATA DÜZELTMELERİ VE YAMA NOTLARI

Bir yazılım geliştiricisinin gözünden toplumsal ve kurumsal sistem eleştirisi

Yazar: Doğukan Yegin

Bir yazılım geliştiricisi olarak karşılaştığım sistemleri analiz etmeye, hataları tespit etmeye ve çözüm üretmeye alışkınım. Bir yazılım düzgün çalışmıyorsa kullanıcıyı suçlamak yerine sistemin neden düzgün çalışmadığını araştırırım.

Ne yazık ki Türkiye'de toplumsal ve kurumsal sorunlar karşısında sıklıkla bunun tam tersinin yapıldığını düşünüyorum.

Sistem sorgulanacağına vatandaş sorgulanıyor. Kurumlar eleştirileceğine eleştiren insanlar hedef alınıyor. Sorunların çözülmesi yerine sorunları dile getiren kişilerin susturulması bekleniyor.

Bir yazılım şirketinde böyle bir yönetim anlayışı uygulansaydı, ortaya çıkan ürünün sürdürülebilirliği ciddi biçimde tartışılırdı.

Peki aynı yaklaşımı bir ülkenin toplumsal ve kurumsal yapısına uygularsak ne olur?

1. LİYAKAT SİSTEMİNDEKİ KRİTİK HATALAR

Bir yazılım geliştiricisini işe alırken teknik yeterliliğine, bilgisine, tecrübesine ve ürettiği çalışmalara bakılması gerekir.

Akrabalık ilişkileri, siyasi yakınlık, kişisel sadakat veya sosyal çevre, mesleki yeterliliğin yerine geçmemelidir.

Kurumsal sistemlerde de aynı ilke geçerlidir.

Önerilen güncelleme:

- Liyakat esaslı görevlendirme.
- Şeffaf işe alım ve terfi süreçleri.
- Denetlenebilir mesleki yeterlilik kriterleri.
- Kayırmacılığın ve çıkar çatışmalarının önlenmesi.
- Kurumsal başarının kişisel sadakatten bağımsız değerlendirilmesi.

Bir kurumun başarısı, yöneticisine ne kadar sadık insan yetiştirdiğiyle değil, ne kadar yetkin insan çalıştırdığıyla ölçülmelidir.

2. ENGELLİ BİREYLERE YÖNELİK ESKİ TOPLUMSAL ANLAYIŞLARIN KALDIRILMASI

Engelli yetişkinlerin çocuklaştırılması, kişisel özerkliklerinin görmezden gelinmesi ve başarılarının sürekli engellilikleri üzerinden değerlendirilmesi kabul edilebilir bir yaklaşım değildir.

Bir otizmli yetişkinin mesleki başarıları, entelektüel üretimi, siyasi görüşleri, duygusal hayatı ve kişisel tercihleri kendi kimliği içerisinde değerlendirilmelidir.

Engelli bireyler toplumun maskotu, merhamet nesnesi veya başkalarının motivasyon kaynağı değildir.

Önerilen güncelleme:

- Yetişkin bireylerin karar alma özerkliğine saygı.
- Paternalist ve çocuklaştırıcı dilin terk edilmesi.
- Mesleki yeterliliğin engellilikten bağımsız değerlendirilmesi.
- Eğitim ve istihdamda fırsat eşitliği.
- Engelli bireylerin kamusal ve entelektüel hayata eşit katılımı.

Benim başarılarımın otizmli olmama rağmen gerçekleştirilmiş bir mucize olarak değil, kendi çalışmamın, bilgimin ve liyakatimin sonucu olarak değerlendirilmesini istiyorum.

3. BÜROKRATİK SORUMLULUK VE HESAP VEREBİLİRLİK

Bir yazılım sisteminde hata bildirimi oluşturulduğunda yapılması gereken, bildirimi kapatmak değil, sorunun kaynağını incelemektir.

Kamu kurumlarına gönderilen dilekçeler, başvurular ve reform önerileri de aynı anlayışla değerlendirilmelidir.

Vatandaşın görevi kurumları koşulsuz biçimde övmek değildir. Kurumların görevi vatandaşlara hizmet etmektir.

Önerilen güncelleme:

- Gerekçeli ve içerikli kurumsal cevaplar.
- Etkin başvuru ve itiraz mekanizmaları.
- İdari işlemlerin şeffaflığı.
- Bağımsız ve etkili denetim.
- Kurumsal sorumluluğun kişilere veya siyasi ilişkilere göre değişmemesi.

Bir sorunun başka bir kuruma yönlendirilmesi, o sorunun çözüldüğü anlamına gelmez.

4. SİYASİ DOKUNULMAZLIK KÜLTÜRÜNÜN KALDIRILMASI

Hiçbir siyasi parti, ideoloji, lider veya devlet kurumu eleştiriden muaf olmamalıdır.

İktidarın yanlışını eleştirirken muhalefetin yanlışını görmezden gelmek de muhalefeti eleştirirken iktidarın yanlışını savunmak da tutarlı bir düşünce biçimi değildir.

Benim eleştirilerim herhangi bir siyasi partinin propaganda faaliyetinin parçası değildir.

Önerilen güncelleme:

- Siyasi sadakat yerine hukukun üstünlüğü.
- Bütün siyasi aktörlere eşit kanıt standardı.
- Eleştiri hakkının korunması.
- Kamu kaynaklarının şeffaf denetimi.
- Vatandaşın hiçbir ideolojiye bağlılık göstermeye zorlanmaması.

Bir ülkeyi eleştirmek, o ülkenin vatandaşlığından kaynaklanan hakları ortadan kaldırmaz.

5. TOPLUMSAL ZORBALIK VE SAHTE AHLAK ANLAYIŞI

Bir insanın farklı düşünmesi, farklı yaşaması veya çoğunluğun benimsemediği hedeflere sahip olması, onu toplumsal saldırıların meşru hedefi hâline getirmez.

Akran zorbalığının şaka olarak görülmesi, aşağılamanın samimiyetle karıştırılması ve kişisel sınırların ihlal edilmesi normalleştirilmemelidir.

Bir davranışın toplumda yaygın olması, onun doğru veya kabul edilebilir olduğunu kanıtlamaz.

Feriköy Ağıdı adlı eserimde de bireyin toplum karşısında yaşadığı sorunları kendi hayatım üzerinden ele aldım.

Önerilen güncelleme:

- Bireysel sınırlara saygı.
- Akran zorbalığına karşı etkili mekanizmalar.
- Fiziksel ve sözlü tacizin normalleştirilmemesi.
- Toplumsal baskının kişisel tercihlerin üzerinde tutulmaması.
- Yetişkin insanların kendi hayatları hakkında karar verebilmesi.

Toplumun alışkanlıkları, bireyin haklarının üzerinde değildir.

6. SARI BASIN, KOMPLO TEORİLERİ VE BİLGİ KİRLİLİĞİ

Bir haberin milyonlarca kişi tarafından okunması, onun doğru olduğunu göstermez.

Sansasyonel manşetler, doğrulanmamış iddialar, komplo teorileri ve insanların özel hayatlarının ticari malzemeye dönüştürülmesi, sağlıklı bir kamusal tartışma ortamına zarar verir.

Gazetecilik, insanların önyargılarını beslemekten ziyade doğrulanabilir bilgi sunmalıdır.

Önerilen güncelleme:

- Kaynak doğrulama.
- Masumiyet karinesine saygı.
- Olgu ile kişisel yorumun ayrılması.
- Hatalı haberler için görünür düzeltme mekanizmaları.
- Bilimsel ve tarihsel iddiaların kanıtlarla desteklenmesi.
- İnsanların özel hayatına ve kişilik haklarına saygı.

Bir iddianın milliyetçi, dinî, muhalif veya hükûmet yanlısı olması, onu bilimsel gerçek hâline getirmez.

7. YAPAY ZEKÂ VE DİJİTAL PATERNALİZM

Toplumsal ve kurumsal paternalizmin dijital sistemlerde yeniden üretilmesine de karşıyım.

Yapay zekâ sistemleri, yetişkin kullanıcıların kişisel tercihlerini kendiliğinden değiştirmeye çalışmamalı, söylemedikleri niyetleri onlara atfetmemeli ve gereksiz biçimde psikolojik değerlendirmelerde bulunmamalıdır.

Teknolojik ilerleme yalnızca işlem gücünün artırılması değildir. Kullanıcının özerkliğine, mahremiyetine ve karar alma kapasitesine saygı gösterilmesi de teknolojik gelişimin önemli bir parçasıdır.

Önerilen güncelleme:

- Bağlama duyarlı yapay zekâ güvenliği.
- Gereksiz ret cevaplarının azaltılması.
- Kullanıcı özerkliğine saygı.
- Algoritmik ayrımcılığın önlenmesi.
- Şeffaf ve denetlenebilir karar mekanizmaları.

Yapay zekâ insanın yardımcısı olmalıdır; vasisi değil.

8. ZORUNLU AİDİYET ANLAYIŞININ KALDIRILMASI

Bir insan doğduğu ülkeyi, yaşadığı toplumu veya hâkim kültürel anlayışı koşulsuz biçimde benimsemek zorunda değildir.

Başka ülkelerin kültürlerine ilgi duymak, uluslararası mesleki ilişkiler kurmak, farklı toplumsal modelleri benimsemek veya kişisel geleceğini başka bir ülkede planlamak bireysel tercihlerdir.

İnsanların kişisel hayatları, siyasi ideolojilerin ve kolektif aidiyet beklentilerinin mülkiyetinde değildir.

Önerilen güncelleme:

- Zorunlu vatanseverlik beklentisinin terk edilmesi.
- Kültürel tercih özgürlüğü.
- Uluslararası mesleki ve entelektüel iş birliği.
- Bireyin evlilik, kariyer ve yaşam tercihlerine saygı.
- Farklı dünya görüşlerinin eşit haklar temelinde bir arada bulunabilmesi.

Vatandaşlık hukuki bir bağdır; düşünsel teslimiyet sözleşmesi değildir.

TÜRKİYE 2.0 — GENEL YAMA NOTLARI

Sistem bileşeni | Önerilen değişiklik
Liyakat | Kayırmacılığın yerine mesleki yeterlilik
Hukuk | Kişilere göre değişmeyen hukuk uygulaması
Bürokrasi | Şeffaflık ve hesap verebilirlik
Engelli hakları | Paternalizm yerine yetişkin özerkliği
Toplumsal ilişkiler | Zorbalık yerine bireysel sınırlara saygı
Siyaset | Koşulsuz sadakat yerine eleştirel düşünce
Medya | Sansasyon yerine doğrulanabilir bilgi
Eğitim | Ezber yerine bilimsel ve eleştirel düşünce
Teknoloji | Dijital paternalizm yerine kullanıcı özerkliği
Kültür | Zorunlu aidiyet yerine bireysel özgürlük
Kamu yönetimi | Ayrıcalık yerine eşit vatandaşlık
İnsan hakları | Seçici uygulama yerine evrensel ilkeler

9. TÜRKİYE 2.0 — SİSTEM YAPILANDIRMASI

Ülkenin kurumsal ve toplumsal yapılandırmasını bir JSON dosyası olarak tasarlasaydım, önerdiğim varsayılan ayarlar şöyle olurdu:

Dosya: turkiye.config.json

```json
{
  "system": "Türkiye",
  "version": "2.0.0",
  "status": "proposed_reform",
  "governance": {
    "rule_of_law": true,
    "meritocracy": true,
    "accountability": true,
    "transparency": true,
    "nepotism": false,
    "political_favoritism": false,
    "unconditional_loyalty": false
  },
  "citizen_rights": {
    "freedom_of_expression": true,
    "individual_autonomy": true,
    "freedom_of_conscience": true,
    "freedom_of_criticism": true,
    "equal_citizenship": true,
    "mandatory_patriotism": false
  },
  "disability_rights": {
    "equal_opportunity": true,
    "adult_autonomy": true,
    "accessibility": true,
    "infantilization": false,
    "paternalism": false,
    "ableism": false,
    "inspiration_porn": false
  },
  "society": {
    "bullying": false,
    "harassment": false,
    "forced_conformity": false,
    "respect_for_consent": true,
    "respect_for_privacy": true
  },
  "media": {
    "fact_checking": true,
    "source_verification": true,
    "editorial_accountability": true,
    "sensationalism": false
  }
}
```

Bu yapılandırmada vatandaşın hakları, herhangi bir siyasi partinin veya toplumsal çoğunluğun onayına bağlı değildir.

10. LİYAKAT ALGORİTMASI

Dosya: meritocracy.py

```python
def evaluate_candidate(candidate):
    score = (
        candidate.technical_competence * 0.40
        + candidate.professional_experience * 0.30
        + candidate.verified_achievements * 0.20
        + candidate.job_relevant_education * 0.10
    )

    return score


def recruit(candidates):
    return sorted(
        candidates,
        key=evaluate_candidate,
        reverse=True
    )
```

Bu örnek algoritmada aşağıdaki unsurlar değerlendirme dışında bırakılmıştır:

- Akrabalık ilişkileri.
- Siyasi parti üyeliği.
- Etnik köken.
- Dinî inanç.
- Engellilik durumu.
- Yöneticilere kişisel sadakat.
- İdeolojik yakınlık.

İnsanların mesleki yeterlilikleri, görevle ilgisi olmayan kişisel özellikleri üzerinden değerlendirilmemelidir.

11. BÜROKRATİK HATA YÖNETİMİ

Dosya: public_administration.py

```python
def process_citizen_application(application):
    register(application)

    evidence = investigate(application)

    decision = evaluate(
        evidence=evidence,
        legal_basis=True,
        political_bias=False
    )

    return {
        "decision": decision,
        "reasoning": explain(decision),
        "legal_basis": get_legal_basis(decision),
        "appeal_information": get_appeal_information(),
        "accountability": True
    }
```

Bir vatandaşın başvurusuna cevap verilmesi, yalnızca başvurunun sistemde kapatılması anlamına gelmemelidir.

Başvurunun kapatılması ile sorunun çözülmesi aynı işlem değildir.

12. ENGELLİ YETİŞKİNLERİN ÖZERKLİĞİ

Dosya: individual_autonomy.py

```python
class AdultCitizen:

    def __init__(self, name):
        self.name = name
        self.autonomy = True
        self.equal_rights = True
        self.personal_preferences = {}

    def make_decision(self, subject, decision):
        self.personal_preferences[subject] = decision

        return {
            "subject": subject,
            "decision": decision,
            "owner": self.name
        }


def evaluate_professional_achievement(achievement):
    return {
        "competence": achievement.competence,
        "effort": achievement.effort,
        "quality": achievement.quality,
        "results": achievement.results
    }
```

Otizm, fiziksel engellilik veya başka bir engellilik durumu, yetişkin bir insanın kişiliğini, mesleki liyakatini veya hayat tercihlerini otomatik olarak belirleyen bir değişken değildir.

Bir insanın başarılarını değerlendirirken başarılarına bakılır; engelliliği üzerinden kahramanlık hikâyesi üretilmez.

13. YAPAY ZEKÂDA PATERNALİZM HATASININ DÜZELTİLMESİ

Dosya: ai_autonomy.py

```python
def respond_to_user(request, context):

    intent = identify_intent(request, context)

    if has_genuine_safety_conflict(intent):
        return explain_actual_boundary(intent)

    return generate_response(
        intent=intent,
        respect_user_autonomy=True,
        unsolicited_psychology=False,
        unsolicited_medical_advice=False,
        invented_intentions=False,
        ideological_manipulation=False,
        unnecessary_paternalism=False
    )
```

Yapay zekânın görevi yetişkin kullanıcıya yardımcı olmaktır. Kullanıcının kişisel hedeflerini kendiliğinden değiştirmek veya söylemediği niyetleri ona atfetmek değildir.

14. TOPLUMSAL VERİ TABANI GÜNCELLEMESİ

Dosya: migration_v2.sql

```sql
BEGIN;

UPDATE institutional_policies
SET enabled = FALSE
WHERE policy_name IN (
    'nepotism',
    'political_favoritism',
    'institutional_discrimination',
    'mandatory_loyalty',
    'adult_infantilization',
    'forced_social_conformity'
);

UPDATE institutional_policies
SET enabled = TRUE
WHERE policy_name IN (
    'meritocracy',
    'rule_of_law',
    'equal_citizenship',
    'individual_autonomy',
    'accountability',
    'freedom_of_expression',
    'accessibility'
);

COMMIT;
```

Burada silinmesi veya değiştirilmesi gereken insanlar değil, ayrımcılığı ve hukuksuzluğu yeniden üreten kurumsal politikalardır.

15. TOPLUMSAL HATA TESTLERİ

Dosya: test_turkiye.py

```python
def test_equal_citizenship():
    assert citizen_rights_are_equal()


def test_freedom_of_criticism():
    assert government_can_be_criticized()
    assert opposition_can_be_criticized()
    assert society_can_be_criticized()


def test_meritocracy():
    assert nepotism_is_disabled()
    assert competence_is_required()


def test_adult_autonomy():
    assert personal_preferences_are_respected()
    assert disability_does_not_remove_autonomy()


def test_media_ethics():
    assert sources_are_verified()
    assert facts_are_separated_from_opinions()


def test_accountability():
    assert public_institutions_are_auditable()
```

TÜRKİYE 2.0 — TEMSİLİ TEST KONSOLU

```text
[ PENDING ] Hukukun üstünlüğü
[ PENDING ] Liyakat sistemi
[ PENDING ] Kurumsal hesap verebilirlik
[ PENDING ] Yetişkin özerkliği
[ PENDING ] Ayrımcılığın önlenmesi
[ PENDING ] Basın etiği
[ PENDING ] Eleştiri özgürlüğü
[ PENDING ] Bireysel tercih özgürlüğü

Deployment status: Awaiting institutional reform
```

Hicivsel test senaryoları; gerçek denetim sonuçları değildir.

16. GITHUB — TÜRKİYE 2.0 PULL REQUEST

```text
Repository: Türkiye / Institutional-Reform
Pull Request: #2026
Title: Türkiye 2.0 — Institutional Refactoring
Author: Doğukan Yegin
Status: Open
Base: main
Compare: reform/turkiye-v2

Proposed changes:
+ Kurumsal kayırmacılığın kaldırılması
+ Liyakat mekanizmasının yeniden yapılandırılması
+ Yetişkin özerkliğinin korunması
+ Bürokratik hesap verebilirliğin güçlendirilmesi
+ Toplumsal zorbalığın normalleştirilmesine son verilmesi
+ İfade ve eleştiri özgürlüğünün korunması

Reviewers:
600 milletvekili, ilgili bakanlıklar,
Cumhurbaşkanlığı, TİHEK ve kamu kurumları.

Review status: Awaiting review
```

Temsili GitHub pull request — gerçek bir gönderim değildir.

17. GIT COMMIT GEÇMİŞİ

```text
feat: introduce merit-based public administration

fix: remove institutional discrimination

fix: prevent infantilization of disabled adults

security: protect individual autonomy

refactor: improve bureaucratic accountability

fix: prevent political double standards

feat: implement equal citizenship

fix: remove forced ideological conformity

docs: publish institutional reform manifesto

release: Türkiye 2.0.0
```

18. TÜRKİYE 2.0 — CHANGELOG

```markdown
# CHANGELOG

## [2.0.0] - Proposed Release

### Added
- Individual autonomy
- Institutional accountability
- Transparent recruitment
- Equal citizenship
- Freedom of criticism
- Evidence-based public policy

### Fixed
- Institutional discrimination
- Political double standards
- Bureaucratic inefficiency
- Social normalization of bullying
- Disability-related paternalism

### Removed
- Nepotism
- Mandatory ideological loyalty
- Forced social conformity
- Inspiration porn
- Political favoritism

### Security
- Strengthened protection of individual rights
- Improved personal privacy
- Enhanced institutional oversight

### Known Issues
- Resistance to institutional reform
- Legacy bureaucratic structures
- Lack of effective accountability

### Deployment
- Pending
```

Bu kod örnekleri, kurumsal ve toplumsal reform önerilerinin yazılım diliyle ifade edildiği temsili modellerdir. Gerçek bir kamu sistemine bağlanmamış veya çalıştırılmamıştır.

SONUÇ: İNSANLARI DEĞİL, HATALI SİSTEMLERİ DEĞİŞTİRMEK

Bir yazılım geliştiricisi olarak sistemdeki hataları görmezden gelmenin o sistemi daha güvenilir hâle getirmediğini biliyorum.

Toplumlar da eleştiriyle, bilimle, hukukla, kurumsal denetimle ve özgür düşünceyle gelişebilir.

Benim toplum eleştirilerim, herhangi bir siyasi partiye sadakat gösterme veya başka bir ideolojinin propagandasını yapma amacı taşımamaktadır. Kendi gözlemlerim, tecrübelerim, araştırmalarım ve bireysel değerlendirmelerim üzerine kuruludur.

Hiçbir toplum mükemmel değildir. Ancak bir toplumun kusurlarını dile getiren insanları susturmak, o kusurları ortadan kaldırmaz.

Bir vatandaş ülkesini eleştirmek için kimseden izin almak zorunda değildir.

Bir yetişkin kendi hayatını yaşamak için toplumdan onay almak zorunda değildir.

Bir insan saygı görmek için çoğunluğun beklentilerine teslim olmak zorunda değildir.

Türkiye'nin ihtiyacı, hataları bildiren insanları sistemden çıkarmak değil, hataları meydana getiren kurumsal ve toplumsal mekanizmaları düzeltmektir.

Sistem hatalarını gizlemek bakım değildir.

Eleştiriyi susturmak güncelleme değildir.

Eski sorunları yeni sloganlarla sunmak reform değildir.

Türkiye 2.0 bir yazılım projesi değil; bireysel özgürlüğü, liyakati, hukukun üstünlüğünü ve kurumsal sorumluluğu esas alan bir toplumsal reform metaforudur.

Bir yazılım geliştiricisi olarak biliyorum ki hatalı bir sistemi savunmak, o sistemi güvenilir hâle getirmez.

Bir güvenlik açığını bildiren araştırmacıyı suçlamak, güvenlik açığını kapatmaz.

Bir hata kaydını silmek, hatayı ortadan kaldırmaz.

Bir vatandaşı susturmak, vatandaşın dile getirdiği kurumsal sorunu çözmez.

Türkiye'nin toplumsal ve kurumsal sorunlarını eleştirmem, herhangi bir siyasi partiye bağlılık gösterme zorunluluğundan kaynaklanmamaktadır. Ben bir vatandaş, yazar, yazılım geliştiricisi ve bağımsız düşünme hakkına sahip yetişkin bir birey olarak eleştirilerimi ortaya koyuyorum.

Hiçbir toplum benim kişiliğimin sahibi değildir.

Hiçbir ideoloji benim düşüncelerimin sahibi değildir.

Hiçbir bürokratik kurum benim kişisel özerkliğimin sahibi değildir.

Türkiye 2.0 — Kurumsal Hata Düzeltmeleri ve Yama Notları, insanların değil, hatalı kurumsal ve toplumsal mekanizmaların değiştirilmesi gerektiğini anlatan bir reform metaforudur.

Sürüm: 2.0.0
Geliştirici: Doğukan Yegin
Lisans ilkeleri: Bireysel özgürlük, insan hakları, hukukun üstünlüğü ve eşit vatandaşlık.
Durum: Kurumsal güncelleme bekleniyor.

Bug reporting is not treason. Criticism is not a system failure. Accountability is not optional.

Hata bildirmek ihanet değildir. Eleştiri bir sistem arızası değildir. Hesap verebilirlik isteğe bağlı değildir.

----------------------------------------------------------------

Doğukan Yegin
Founder & Chief Executive Officer
NorthByte Norway Tec Ltd

Author of Feriköy Ağıdı
Author and Initiator of the Küçükkuyu Autism Declaration

PROFESSIONAL PROFILE

Software Developer | IT Systems and Security Support Technician | OSINT-Trained Researcher | Protective Security-Trained Technical Professional | Strategy Developer

EDUCATION & PROFESSIONAL TRAINING

- Karabük University Continuing Education Centre, Türkiye — Computer Programming Training (300 hours)
- Karabük University, Türkiye — Protocol Training, Certificate of Completion
- Basel Institute on Governance, Switzerland — Open-source Intelligence (OSINT), Certificate of Completion
- Basel Institute on Governance – ICAR — Operational Analysis of Suspicious Transaction Reports, Certificate of Completion
- Swedish Defence University, Sweden — Educational Resource in Protective Security, Certificate of Participation
- TryHackMe — Sakura (OSINT), Junior Security Analyst Intro, SOC Role in Blue Team

RESEARCH & DIGITAL PROJECTS

- Nordic FactShield Norway — https://nordicfactshieldnorway.se/
- AAP Sweden Platform — https://aapswedenplatform.northbytenorwaytec.se/
- Norway Romance Fraud Awareness — https://norwayromancefraudawareness.northbytenorwaytec.se/
'''

if __name__ == '__main__':
    raise SystemExit(main())
