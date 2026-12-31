<p><a href="https://younesberiane.github.io">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark) and (max-width: 640px)" srcset="assets/lid-dark-m-still.webp">
    <source media="(prefers-reduced-motion: reduce) and (max-width: 640px)" srcset="assets/lid-light-m-still.webp">
    <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/lid-dark-still.webp">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/lid-light-still.webp">
    <source media="(prefers-color-scheme: dark) and (max-width: 640px)" srcset="assets/lid-dark-m.webp">
    <source media="(max-width: 640px)" srcset="assets/lid-light-m.webp">
    <source media="(prefers-color-scheme: dark)" srcset="assets/lid-dark.webp">
    <img alt="A laptop lid covered in stickers. Each sticker is an open source project that accepted a fix from my AI agents. In the middle, the initials Y.B." src="assets/lid-light.webp" width="100%">
  </picture>
</a></p>

I'm Younes Beriane, a digital marketing student at Rennes School of Business in France.

**Available for a digital marketing internship from 26 April to 31 August 2027, then for an apprenticeship from September 2027.**

Disponible pour un stage en marketing digital du 26 avril au 31 août 2027, puis pour une alternance dès septembre 2027.

[Portfolio](https://younesberiane.github.io) &nbsp; [LinkedIn](https://www.linkedin.com/in/younes-beriane-770267390/) &nbsp; [Email me](mailto:ynsberiane@gmail.com)

### My AI agents repair software that other people use

One agent takes a problem reported in an open source project, writes the fix and tests it. A second agent, which did not write it, checks it. Then the people who run the project decide. 105 projects have accepted at least one fix, and every sticker on the lid is one of them.

| Project | What was wrong |
|---|---|
| [Ghost](https://github.com/TryGhost/Ghost/pull/31511), newsletters | A free subscription stayed active after it was removed. |
| [Umami](https://github.com/umami-software/umami/pull/4648), web analytics | A single click recorded on a longer page shifted the whole click map. |
| [Strapi](https://github.com/strapi/strapi/pull/28017), website content | A failed event notification after a save stopped the whole program. |
| [SkillSpector](https://github.com/NVIDIA/SkillSpector/pull/774), NVIDIA's security scanner | A project's optional components were not checked by the security scan. |
| [Python](https://github.com/python/cpython/pull/159307), programming language | When a task failed, the error report lost the information tied to that task. |
| [Harper](https://github.com/Automattic/harper/pull/4450), grammar checker | It wrongly flagged ¥380 and suggested separating the sign from the amount. |
| [Superset](https://github.com/apache/superset/pull/44866), dashboards | A user who had edited their profile could no longer be deleted. |
| [three.js](https://github.com/mrdoob/three.js/pull/34729), 3D on the web | After some drawings, the image was not cleared and the old content stayed on screen. |

<details>
<summary>All 178 accepted fixes in 105 projects</summary>

<br>

<!-- merged:start -->
| Project | Stars | What it fixes |
|---|--:|---|
| [openclaw/openclaw #161454](https://github.com/openclaw/openclaw/pull/161454) | 397.2k | With several AI agents, the summary before speech failed and the spoken reply was cut short. |
| [affaan-m/ECC #3267](https://github.com/affaan-m/ECC/pull/3267) | 332.4k | A settings folder chosen by the user was ignored and data went elsewhere. |
| [affaan-m/ECC #3525](https://github.com/affaan-m/ECC/pull/3525) | 332.4k | An unreadable evaluation gave a 0% score instead of reporting an error. |
| [nextlevelbuilder/ui-ux-pro-max-skill #526](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/pull/526) | 176.9k | The icon generator damaged some drawings and cut detailed icons off before the end. |
| [harry0703/MoneyPrinterTurbo #1585](https://github.com/harry0703/MoneyPrinterTurbo/pull/1585) | 151.6k | With no video folder given, the tool still ran the command, which failed. |
| [debpalash/VoiceStudio #2174](https://github.com/debpalash/VoiceStudio/pull/2174) | 138.5k | British English was refused for the voice when it was given by name. |
| [debpalash/VoiceStudio #2444](https://github.com/debpalash/VoiceStudio/pull/2444) | 138.5k | For a voice sample that was too long, the error message asked for a transcript that would not help. |
| [thedotmack/claude-mem #4767](https://github.com/thedotmack/claude-mem/pull/4767) | 124.7k | Asking for help on a command ran that command, which could delete files. |
| [thedotmack/claude-mem #4879](https://github.com/thedotmack/claude-mem/pull/4879) | 124.7k | With no known working folder, every record sent by the plugin was rejected. |
| [mrdoob/three.js #34729](https://github.com/mrdoob/three.js/pull/34729) | 123.6k | After some drawings, the image was not cleared and the old content stayed on screen. |
| [mui/material-ui #49481](https://github.com/mui/material-ui/pull/49481) | 99.6k | Some theme values were described as numbers although they were text. |
| [tailwindlabs/tailwindcss #20569](https://github.com/tailwindlabs/tailwindcss/pull/20569) | 99.4k | In Safari’s preview version, fallback styles overrode the chosen styles. |
| [KnowifyLab/Understand-Anything #728](https://github.com/KnowifyLab/Understand-Anything/pull/728) | 98.5k | Some links between Python files were missing from the code map. |
| [OpenMontageInc/OpenMontage #773](https://github.com/OpenMontageInc/OpenMontage/pull/773) | 92.1k | A fade-out on an audio track with no readable duration failed without naming the file. |
| [rtk-ai/rtk #4356](https://github.com/rtk-ai/rtk/pull/4356) | 91.9k | The tool had no effect with Vibe because it did not recognise the name used for commands. |
| [unclecode/crawl4ai #2329](https://github.com/unclecode/crawl4ai/pull/2329) | 89.6k | Two words separated by an empty element ended up joined in the extracted text. |
| [unclecode/crawl4ai #2339](https://github.com/unclecode/crawl4ai/pull/2339) | 89.6k | Crawling a site could go far beyond the maximum number of pages requested. |
| [bytedance/deer-flow #7037](https://github.com/bytedance/deer-flow/pull/7037) | 87.9k | Web search result addresses were not checked before reaching the AI agent. |
| [unslothai/unsloth #12733](https://github.com/unslothai/unsloth/pull/12733) | 86.1k | A network address already in square brackets got them doubled and became invalid. |
| [unslothai/unsloth #13790](https://github.com/unslothai/unsloth/pull/13790) | 86.1k | After a dropped connection, the image generation was started a second time. |
| [ruvnet/ruflo #3571](https://github.com/ruvnet/ruflo/pull/3571) | 85.8k | Data saved under an invalid name could then be neither exported nor deleted. |
| [ruvnet/ruflo #3636](https://github.com/ruvnet/ruflo/pull/3636) | 85.8k | Links between decision records were never saved because of a refused character. |
| [headroomlabs-ai/headroom #3944](https://github.com/headroomlabs-ai/headroom/pull/3944) | 82.8k | An error in the request was reported as a server error, which blocked the fallback. |
| [headroomlabs-ai/headroom #4308](https://github.com/headroomlabs-ai/headroom/pull/4308) | 82.8k | The model list could be requested from the wrong service, which then got a key meant for another. |
| [headroomlabs-ai/headroom #4445](https://github.com/headroomlabs-ai/headroom/pull/4445) | 82.8k | In some Docker versions, the program’s data did not go to the intended storage volume. |
| [Fission-AI/OpenSpec #2028](https://github.com/Fission-AI/OpenSpec/pull/2028) | 78.1k | The check could not find the reference documents when they had other names. |
| [Fission-AI/OpenSpec #2052](https://github.com/Fission-AI/OpenSpec/pull/2052) | 78.1k | Archiving was refused when a project folder was a link to another location. |
| [nestjs/nest #17972](https://github.com/nestjs/nest/pull/17972) | 77.5k | An error sent by the server in its reply also came back as if it came from the client. |
| [hindsightai/hindsight #4752](https://github.com/hindsightai/hindsight/pull/4752) | 77.3k | Every request sent to Anthropic failed with a recent version of its library. |
| [openbq-org/OpenBB #7800](https://github.com/openbq-org/OpenBB/pull/7800) | 77.3k | The generated code was unusable when a name started with a digit or was a reserved word. |
| [python/cpython #159307](https://github.com/python/cpython/pull/159307) | 77.1k | When a task failed, the error report lost the information tied to that task. |
| [apache/superset #44866](https://github.com/apache/superset/pull/44866) | 76.2k | A user who had edited their profile could no longer be deleted. |
| [strapi/strapi #28017](https://github.com/strapi/strapi/pull/28017) | 73.7k | A failed event notification after a save stopped the whole program. |
| [docling-project/docling #4476](https://github.com/docling-project/docling/pull/4476) | 72.6k | Some old Word files were mistaken for Excel or PowerPoint and could not be processed. |
| [moby/moby #53921](https://github.com/moby/moby/pull/53921) | 72.6k | The container list did not appear at all when the size of a single one could not be computed. |
| [cline/cline #14520](https://github.com/cline/cline/pull/14520) | 72.5k | The weight of images was overestimated, so the conversation could be summarised too early. |
| [code-yeongyu/oh-my-openagent #9242](https://github.com/code-yeongyu/oh-my-openagent/pull/9242) | 71.7k | Automated test runs used the user’s real memory folder. |
| [code-yeongyu/oh-my-openagent #9674](https://github.com/code-yeongyu/oh-my-openagent/pull/9674) | 71.7k | A check failed because of old files unrelated to the current test run. |
| [HKUDS/DeepTutor #1992](https://github.com/HKUDS/DeepTutor/pull/1992) | 70.1k | The identifier sent to the AI service changed mid-conversation, each time the summary was updated. |
| [HKUDS/DeepTutor #2000](https://github.com/HKUDS/DeepTutor/pull/2000) | 70.1k | The tutor received only the letter of the chosen answer and could misjudge a correct one. |
| [tw93/Pake #1393](https://github.com/tw93/Pake/pull/1393) | 64.9k | On Linux, the app window showed up with a generic icon in the dock. |
| [multica-ai/multica #8967](https://github.com/multica-ai/multica/pull/8967) | 62.5k | When the usage limit was reached, people were wrongly told to fix valid credentials. |
| [multica-ai/multica #9018](https://github.com/multica-ai/multica/pull/9018) | 62.5k | When the automatic clean-up stopped a task, no comment reported its failure. |
| [rclone/rclone #10040](https://github.com/rclone/rclone/pull/10040) | 62.1k | Access to a Nextcloud public share was refused unless a setting was added by hand. |
| [MemPalace/mempalace #2628](https://github.com/MemPalace/mempalace/pull/2628) | 61.2k | The repair could report a healthy database as corrupt, then stop. |
| [TryGhost/Ghost #31511](https://github.com/TryGhost/Ghost/pull/31511) | 56.1k | A free subscription stayed active after it was removed. |
| [CherryHQ/cherry-studio #21979](https://github.com/CherryHQ/cherry-studio/pull/21979) | 55k | The remote session was dropped when a slow phone could not keep up. |
| [expo/expo #51194](https://github.com/expo/expo/pull/51194) | 54.4k | On a screen change, the navigation could still report the previous screen. |
| [MHSanaei/3x-ui #6736](https://github.com/MHSanaei/3x-ui/pull/6736) | 52.4k | The client list stayed empty until the window was closed and reopened. |
| [mudler/LocalAI #12766](https://github.com/mudler/LocalAI/pull/12766) | 51.2k | The synthetic voice always spoke English, with no setting to choose another language. |
| [abhigyanpatwari/GitNexus #3478](https://github.com/abhigyanpatwari/GitNexus/pull/3478) | 49.4k | Code grouping was never interrupted, even after its time limit had passed. |
| [zhayujie/CowAgent #3357](https://github.com/zhayujie/CowAgent/pull/3357) | 48.6k | In read-only mode, git commands that only read were refused because of their options. |
| [soxoj/maigret #3198](https://github.com/soxoj/maigret/pull/3198) | 42.5k | The tool reported an account on the CGTrader site for every name searched, existing or not. |
| [gofiber/fiber #4728](https://github.com/gofiber/fiber/pull/4728) | 41.2k | A file access rule did not check the requested address precisely enough. |
| [umami-software/umami #4648](https://github.com/umami-software/umami/pull/4648) | 41.2k | A single click recorded on a longer page shifted the whole click map. |
| [google/langextract #577](https://github.com/google/langextract/pull/577) | 40.2k | Converting a document changed the original data, and a second conversion failed. |
| [TriliumNext/Trilium #11895](https://github.com/TriliumNext/Trilium/pull/11895) | 39.8k | On switching notes, the preview still showed the previous note’s content. |
| [ueberdosis/tiptap #8414](https://github.com/ueberdosis/tiptap/pull/8414) | 39.4k | An exclamation mark right before a link turned that link into an image. |
| [restic/restic #22086](https://github.com/restic/restic/pull/22086) | 38.4k | Restoring a backup over some linked files left empty areas inside them. |
| [solidjs/solid #3716](https://github.com/solidjs/solid/pull/3716) | 37.3k | A diagnostic tool wrongly reported some recalculations as wasted. |
| [solidjs/solid #3730](https://github.com/solidjs/solid/pull/3730) | 37.3k | After certain tags, all the rest of the page template was read as plain text. |
| [MetaCubeX/mihomo #3283](https://github.com/MetaCubeX/mihomo/pull/3283) | 37.1k | After a settings reload, the same address could be given to two sites. |
| [dgtlmoon/changedetection.io #4495](https://github.com/dgtlmoon/changedetection.io/pull/4495) | 36.8k | With stock tracking turned off, the error message still talked about stock. |
| [qdrant/qdrant #10870](https://github.com/qdrant/qdrant/pull/10870) | 36.2k | Adding a new type of data to an indexed collection broke data merges and search. |
| [qdrant/qdrant #10948](https://github.com/qdrant/qdrant/pull/10948) | 36.2k | An alias could take the name of an existing collection and then received its requests. |
| [t8y2/dbx #10275](https://github.com/t8y2/dbx/pull/10275) | 35.4k | Column names were not always suggested while typing inside an SQL function. |
| [dream-num/univer #7744](https://github.com/dream-num/univer/pull/7744) | 32.8k | The help card stayed in place and covered the text of a long formula. |
| [floci-io/floci #5119](https://github.com/floci-io/floci/pull/5119) | 32.8k | An SQL query failed when a parameter name started with a digit. |
| [floci-io/floci #5120](https://github.com/floci-io/floci/pull/5120) | 32.8k | An oversized database response was accepted, unlike on the real service. |
| [floci-io/floci #5981](https://github.com/floci-io/floci/pull/5981) | 32.8k | Settings chosen for a database were never applied to it. |
| [floci-io/floci #6056](https://github.com/floci-io/floci/pull/6056) | 32.8k | A security certificate still in use could be deleted. |
| [QwenLM/qwen-code #13077](https://github.com/QwenLM/qwen-code/pull/13077) | 31.7k | When the program could not start, it closed without showing any message. |
| [vercel/turborepo #14418](https://github.com/vercel/turborepo/pull/14418) | 31.5k | Updating a guidance file replaced a link to another file with a regular file. |
| [vercel/turborepo #14868](https://github.com/vercel/turborepo/pull/14868) | 31.5k | A list command reported a crash when the program reading its output had closed. |
| [NVIDIA/SkillSpector #637](https://github.com/NVIDIA/SkillSpector/pull/637) | 31.3k | An alert already accepted came back when the same finding appeared in two files. |
| [NVIDIA/SkillSpector #774](https://github.com/NVIDIA/SkillSpector/pull/774) | 31.3k | A project’s optional components were not checked by the security scan. |
| [fyne-io/fyne #6574](https://github.com/fyne-io/fyne/pull/6574) | 28.9k | A tree list showed up flat after its data was reloaded. |
| [valkey-io/valkey #4941](https://github.com/valkey-io/valkey/pull/4941) | 28.2k | Moving or copying an entry during a save could make the backup file unreadable. |
| [mihomo-party-org/clash-party #2248](https://github.com/mihomo-party-org/clash-party/pull/2248) | 27.8k | On a slow computer, administrator rights could go unrecognised for the whole session. |
| [angular/angular-cli #34400](https://github.com/angular/angular-cli/pull/34400) | 27k | Beyond the first ten files of a web page, the integrity of the others was not checked. |
| [lvgl/lvgl #10850](https://github.com/lvgl/lvgl/pull/10850) | 25.5k | Letter spacing data in a font file was not checked when loaded. |
| [eosphoros-ai/DB-GPT #3264](https://github.com/eosphoros-ai/DB-GPT/pull/3264) | 20.5k | Two access points used to approve actions did not require the configured access key. |
| [gfx-rs/wgpu #10458](https://github.com/gfx-rs/wgpu/pull/10458) | 19k | Invalid graphics code crashed the program instead of giving an error message. |
| [Automattic/harper #4450](https://github.com/Automattic/harper/pull/4450) | 18.7k | The grammar checker wrongly flagged ¥380 and suggested separating the sign from the amount. |
| [opensandbox-group/OpenSandbox #2082](https://github.com/opensandbox-group/OpenSandbox/pull/2082) | 18.7k | Renewing an environment that was already paused made it fail. |
| [langchain-ai/openwiki #914](https://github.com/langchain-ai/openwiki/pull/914) | 18.5k | An old section stayed in the file and the new one was added as a duplicate. |
| [langchain-ai/openwiki #986](https://github.com/langchain-ai/openwiki/pull/986) | 18.5k | Links pointing to specific lines of a file were wrongly reported as broken. |
| [dagster-io/dagster #34245](https://github.com/dagster-io/dagster/pull/34245) | 16.6k | Two test selection modes gave an error instead of working. |
| [rjsf-team/react-jsonschema-form #5397](https://github.com/rjsf-team/react-jsonschema-form/pull/5397) | 16k | A date field stayed empty when the date was given as a number. |
| [rjsf-team/react-jsonschema-form #5443](https://github.com/rjsf-team/react-jsonschema-form/pull/5443) | 16k | The same error message was shown twice under a form field. |
| [rjsf-team/react-jsonschema-form #5450](https://github.com/rjsf-team/react-jsonschema-form/pull/5450) | 16k | A form field lost its column width when the setting had no entry for it. |
| [semantica-agi/semantica #1844](https://github.com/semantica-agi/semantica/pull/1844) | 15.2k | A ranking calculation redid the same preparation work for every point of the graph. |
| [semantica-agi/semantica #1847](https://github.com/semantica-agi/semantica/pull/1847) | 15.2k | After an update, saving could still write the old data. |
| [open-gsd/gsd-core #5030](https://github.com/open-gsd/gsd-core/pull/5030) | 12.7k | If the given folder could not be found, the tool wrongly concluded that the plan covered nothing. |
| [maplibre/maplibre-gl-js #8553](https://github.com/maplibre/maplibre-gl-js/pull/8553) | 12.5k | On the globe, framing an area with margins that were too large raised an error. |
| [maplibre/maplibre-gl-js #8554](https://github.com/maplibre/maplibre-gl-js/pull/8554) | 12.5k | Relief colours were wrong with certain elevation data settings. |
| [MakazhanAlpamys/Soup #1256](https://github.com/MakazhanAlpamys/Soup/pull/1256) | 11.5k | Some shrunk AI models could not be saved and the command failed. |
| [MakazhanAlpamys/Soup #1377](https://github.com/MakazhanAlpamys/Soup/pull/1377) | 11.5k | In a narrow window, a test could pass although the warning it should catch was displayed. |
| [MakazhanAlpamys/Soup #1382](https://github.com/MakazhanAlpamys/Soup/pull/1382) | 11.5k | Performance results could name a code version other than the one actually run. |
| [MakazhanAlpamys/Soup #1454](https://github.com/MakazhanAlpamys/Soup/pull/1454) | 11.5k | A failure during the operation lost the previous file. |
| [MakazhanAlpamys/Soup #1456](https://github.com/MakazhanAlpamys/Soup/pull/1456) | 11.5k | An option allowing code shipped with a model was accepted but had no effect. |
| [MakazhanAlpamys/Soup #1460](https://github.com/MakazhanAlpamys/Soup/pull/1460) | 11.5k | In three commands, the choice of the processor was ignored in favour of the graphics card. |
| [MakazhanAlpamys/Soup #1473](https://github.com/MakazhanAlpamys/Soup/pull/1473) | 11.5k | The automatic setup turned on an option incompatible with some compressed models. |
| [MakazhanAlpamys/Soup #1479](https://github.com/MakazhanAlpamys/Soup/pull/1479) | 11.5k | The model server ignored the requested processor and accepted unknown values. |
| [MakazhanAlpamys/Soup #1709](https://github.com/MakazhanAlpamys/Soup/pull/1709) | 11.5k | The disk space shown described a copy to be created, not the one already there. |
| [MakazhanAlpamys/Soup #2063](https://github.com/MakazhanAlpamys/Soup/pull/2063) | 11.5k | Valid adapter files were reported as corrupt because of their number format. |
| [Tencent/BrowserSkill #283](https://github.com/Tencent/BrowserSkill/pull/283) | 11.3k | After the plugin was reloaded, the browser tools could stay unavailable. |
| [alvinunreal/oh-my-opencode-slim #1369](https://github.com/alvinunreal/oh-my-opencode-slim/pull/1369) | 10.7k | After a restart, outdated text could be sent instead of the current text. |
| [alvinunreal/oh-my-opencode-slim #1458](https://github.com/alvinunreal/oh-my-opencode-slim/pull/1458) | 10.7k | When the conversation was shortened, every saved copy of the task board could be deleted. |
| [alvinunreal/oh-my-opencode-slim #1468](https://github.com/alvinunreal/oh-my-opencode-slim/pull/1468) | 10.7k | An AI agent was recorded under a technical code and shown with a default image. |
| [alvinunreal/oh-my-opencode-slim #1472](https://github.com/alvinunreal/oh-my-opencode-slim/pull/1472) | 10.7k | A helper could stay on screen indefinitely although its task had finished. |
| [repowise-dev/repowise #2632](https://github.com/repowise-dev/repowise/pull/2632) | 8.7k | A loading failure was shown as if no test existed for the file. |
| [repowise-dev/repowise #2639](https://github.com/repowise-dev/repowise/pull/2639) | 8.7k | Files at the root of the project disappeared from search results. |
| [ArcReel/ArcReel #2787](https://github.com/ArcReel/ArcReel/pull/2787) | 7.9k | Some AI models able to read images were refused for tasks with images. |
| [ArcReel/ArcReel #2927](https://github.com/ArcReel/ArcReel/pull/2927) | 7.9k | A response that was not an image was saved as an image. |
| [conorbronsdon/avoid-ai-writing #359](https://github.com/conorbronsdon/avoid-ai-writing/pull/359) | 7.1k | Ordinary sentences were wrongly flagged as an AI writing habit. |
| [apache/maka #5455](https://github.com/apache/maka/pull/5455) | 6.2k | Nothing flagged that a change made the installed application heavier. |
| [TabularisDB/tabularis #831](https://github.com/TabularisDB/tabularis/pull/831) | 5.9k | A table’s scroll position was lost on every tab switch. |
| [TabularisDB/tabularis #838](https://github.com/TabularisDB/tabularis/pull/838) | 5.9k | When several results were shown, the tables lost their scroll position. |
| [eugeniughelbur/obsidian-second-brain #310](https://github.com/eugeniughelbur/obsidian-second-brain/pull/310) | 5.8k | On some Windows PCs, 45 automated tests failed because the wrong program was started. |
| [eugeniughelbur/obsidian-second-brain #346](https://github.com/eugeniughelbur/obsidian-second-brain/pull/346) | 5.8k | The check of a brand new notebook reported ten missing notes and two unlinked notes. |
| [eugeniughelbur/obsidian-second-brain #347](https://github.com/eugeniughelbur/obsidian-second-brain/pull/347) | 5.8k | An end-of-session task could start on every message and trigger itself again. |
| [kirodotdev/KiroCrew #15120](https://github.com/kirodotdev/KiroCrew/pull/15120) | 5.6k | The answer looked missing when a system notice arrived right after it. |
| [kirodotdev/KiroCrew #15127](https://github.com/kirodotdev/KiroCrew/pull/15127) | 5.6k | A fact deleted from the AI agent’s memory came back without notice. |
| [kirodotdev/KiroCrew #15233](https://github.com/kirodotdev/KiroCrew/pull/15233) | 5.6k | The technical log filled up with false alarms in a normal situation. |
| [ministackorg/ministack #1855](https://github.com/ministackorg/ministack/pull/1855) | 5.3k | A function that ran past its time limit was counted as a success. |
| [ministackorg/ministack #1968](https://github.com/ministackorg/ministack/pull/1968) | 5.3k | Functions started in the wrong folder and could miss their settings files. |
| [ministackorg/ministack #2064](https://github.com/ministackorg/ministack/pull/2064) | 5.3k | Access rights were checked incorrectly for grouped database operations. |
| [skyhook-io/radar #1895](https://github.com/skyhook-io/radar/pull/1895) | 4.6k | An install of the Istio software was not detected if its name included a version label. |
| [Soju06/codex-lb #2517](https://github.com/Soju06/codex-lb/pull/2517) | 3.6k | Requests from one of the client programs were counted in the “other” category. |
| [neomjs/neo #19154](https://github.com/neomjs/neo/pull/19154) | 3.4k | The program did not recognise that a button belonged to one of its component families. |
| [remult/remult #1047](https://github.com/remult/remult/pull/1047) | 3.2k | Updating a record with no id gave a raw technical error instead of a not-found message. |
| [snapotter-hq/SnapOtter #1229](https://github.com/snapotter-hq/SnapOtter/pull/1229) | 3.1k | Photos rotated automatically were compressed a second time and lost quality. |
| [snapotter-hq/SnapOtter #1230](https://github.com/snapotter-hq/SnapOtter/pull/1230) | 3.1k | A two-finger pinch on a single point gave an invalid zoom that stopped some tools working. |
| [snapotter-hq/SnapOtter #1231](https://github.com/snapotter-hq/SnapOtter/pull/1231) | 3.1k | A failed deep enhancement of an image left no trace in the technical log. |
| [snapotter-hq/SnapOtter #1247](https://github.com/snapotter-hq/SnapOtter/pull/1247) | 3.1k | During a forced import, a missing row could not be detected. |
| [snapotter-hq/SnapOtter #1638](https://github.com/snapotter-hq/SnapOtter/pull/1638) | 3.1k | Installation failed on machines where a memory limit file did not exist. |
| [snapotter-hq/SnapOtter #1650](https://github.com/snapotter-hq/SnapOtter/pull/1650) | 3.1k | The automated tests created data folders inside the project folder. |
| [snapotter-hq/SnapOtter #1663](https://github.com/snapotter-hq/SnapOtter/pull/1663) | 3.1k | Downloading two image tiles in quick succession cleared the second one’s loading indicator too early. |
| [snapotter-hq/SnapOtter #1667](https://github.com/snapotter-hq/SnapOtter/pull/1667) | 3.1k | A server failure, such as full storage, was reported as an invalid file. |
| [snapotter-hq/SnapOtter #2014](https://github.com/snapotter-hq/SnapOtter/pull/2014) | 3.1k | A group creation that failed partway left a half-created group behind. |
| [snapotter-hq/SnapOtter #2890](https://github.com/snapotter-hq/SnapOtter/pull/2890) | 3.1k | The collage tool accepted files that were not images without any warning. |
| [zzet/gortex #826](https://github.com/zzet/gortex/pull/826) | 3.1k | Text inside comments or quotes was mistaken for real code. |
| [zzet/gortex #842](https://github.com/zzet/gortex/pull/842) | 3.1k | Settings were installed in a file the coding assistant did not read, so they never took effect. |
| [rust-lang/libc #5560](https://github.com/rust-lang/libc/pull/5560) | 2.7k | The version for the FreeBSD system lacked some options for renaming files. |
| [jsverse/transloco #1026](https://github.com/jsverse/transloco/pull/1026) | 2.3k | The sort setting was ignored for one of the translation file formats. |
| [unstablebuild/rune #141](https://github.com/unstablebuild/rune/pull/141) | 2k | In a multiple-choice list, the space bar ticked nothing and Enter cancelled the question. |
| [unstablebuild/rune #182](https://github.com/unstablebuild/rune/pull/182) | 2k | Deleting the previous word also removed the character under the cursor. |
| [unstablebuild/rune #185](https://github.com/unstablebuild/rune/pull/185) | 2k | Jumping to a character during a text selection cancelled that selection. |
| [LargeModGames/spotatui #648](https://github.com/LargeModGames/spotatui/pull/648) | 2k | On-screen hints showed the default key instead of the one the user had chosen. |
| [LargeModGames/spotatui #744](https://github.com/LargeModGames/spotatui/pull/744) | 2k | In a scrolled settings list, a click selected a row out of view. |
| [camunda/camunda-modeler #6223](https://github.com/camunda/camunda-modeler/pull/6223) | 1.7k | The diagram could appear shifted in the overview after the panel was reopened. |
| [mixelpixx/Konnect #726](https://github.com/mixelpixx/Konnect/pull/726) | 1.5k | The parts search found nothing if the words were not in the same order. |
| [reticlehq/reticle #1169](https://github.com/reticlehq/reticle/pull/1169) | 1.4k | A button with a label attached was reported as having no name. |
| [reticlehq/reticle #1170](https://github.com/reticlehq/reticle/pull/1170) | 1.4k | A message claimed no data store was registered although one was. |
| [reticlehq/reticle #1182](https://github.com/reticlehq/reticle/pull/1182) | 1.4k | A version number that went up after a successful save was taken for lost data. |
| [reticlehq/reticle #1183](https://github.com/reticlehq/reticle/pull/1183) | 1.4k | Setup wrongly said a tool was missing although it was available another way. |
| [reticlehq/reticle #1188](https://github.com/reticlehq/reticle/pull/1188) | 1.4k | A misnamed piece of starting data was silently ignored and the tool said it was ready. |
| [reticlehq/reticle #1192](https://github.com/reticlehq/reticle/pull/1192) | 1.4k | An AI agent attached to a live session was wrongly told that no app had ever connected. |
| [reticlehq/reticle #1381](https://github.com/reticlehq/reticle/pull/1381) | 1.4k | A page that redirected to the login page lost the link with the reserved session. |
| [reticlehq/reticle #1382](https://github.com/reticlehq/reticle/pull/1382) | 1.4k | After another session, flows that had just passed their tests showed as not checked. |
| [reticlehq/reticle #1605](https://github.com/reticlehq/reticle/pull/1605) | 1.4k | A message said no flow tested a component although a flow had tested it. |
| [desplega-ai/agent-swarm #1652](https://github.com/desplega-ai/agent-swarm/pull/1652) | 1.3k | Costs for one of the AI providers were refused when recorded. |
| [rust-fuzz/arbitrary #242](https://github.com/rust-fuzz/arbitrary/pull/242) | 894 | The project stayed stuck on an old version of a component it depends on. |
| [bazelbuild/rules_rust #4282](https://github.com/bazelbuild/rules_rust/pull/4282) | 864 | The minimum Apple system version was not passed on, which caused a warning. |
| [Harry-kp/vortix #361](https://github.com/Harry-kp/vortix/pull/361) | 832 | The help did not mention two keys used to switch panels. |
| [wainmann/agent-manager #643](https://github.com/wainmann/agent-manager/pull/643) | 751 | A queued message was shown in place of Gemini’s last reply. |
| [wainmann/agent-manager #644](https://github.com/wainmann/agent-manager/pull/644) | 751 | A message sent while Codex was working was quoted as its reply. |
| [apmantza/pi-lens #3486](https://github.com/apmantza/pi-lens/pull/3486) | 571 | If a file was edited during the analysis, the result could be about the old version. |
| [apmantza/pi-lens #3643](https://github.com/apmantza/pi-lens/pull/3643) | 571 | The timing of a file analysis went missing once the history was full. |
| [apmantza/pi-lens #3997](https://github.com/apmantza/pi-lens/pull/3997) | 571 | A safeguard against deleting a folder let some commands through. |
| [Cotal-AI/Cotal #2252](https://github.com/Cotal-AI/Cotal/pull/2252) | 439 | A task waiting for a condition failed with an error message in some setups. |
| [Cotal-AI/Cotal #2657](https://github.com/Cotal-AI/Cotal/pull/2657) | 439 | A command was refused if an extension install was finishing at the same moment. |
| [Cotal-AI/Cotal #2668](https://github.com/Cotal-AI/Cotal/pull/2668) | 439 | When the dashboard did not start in time, the error message gave no reason. |
| [Cotal-AI/Cotal #2694](https://github.com/Cotal-AI/Cotal/pull/2694) | 439 | The error message when removing a service did not tell two different causes apart. |
| [Cotal-AI/Cotal #4080](https://github.com/Cotal-AI/Cotal/pull/4080) | 439 | A check that finished after the add-on was stopped could shut down the host program. |
| [selimfirat/pysad #213](https://github.com/selimfirat/pysad/pull/213) | 329 | The calculation failed when the scores were given as a plain list. |
| [StellarTickets/backend #322](https://github.com/StellarTickets/backend/pull/322) | 0 | The same email address typed with different capitals counted as two accounts. |
<!-- merged:end -->

</details>

### Marketing

At GIE Monétique (card payments, Algiers), I analysed the results of a multichannel campaign that included Google Ads and Meta Ads, and made recommendations for the next one. I have set up sending domains (SPF, DKIM, DMARC) for Mailchimp and Mailgun, and I hold the CompTIA Security+ certificate.
