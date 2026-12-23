# Changelog

All notable changes to this project are documented here.

<!-- version list -->

## v0.1.5 (2026-12-23)

### Bug Fixes

- Run long text through the model in sentence chunks
  ([`f28eb11`](https://github.com/rm-hull/piitag/commit/f28eb1120d444f3970107cf506f8443c5551fb8c))


## v0.1.4 (2026-12-23)

### Bug Fixes

- Filter valid model revisions by TFLite asset existence
  ([`6c35679`](https://github.com/rm-hull/piitag/commit/6c35679da6a134db807e5b105343d104cd3a8a16))

### Build System

- **deps**: Bump astral-sh/setup-uv from 10.3.3 to 10.4.0
  ([#22](https://github.com/rm-hull/piitag/pull/22),
  [`84ecee2`](https://github.com/rm-hull/piitag/commit/84ecee24fd0989bbfd334d8889aff8a54b59c4da))

- **deps**: Bump astral-sh/setup-uv from 10.4.0 to 10.4.2
  ([#25](https://github.com/rm-hull/piitag/pull/25),
  [`c885680`](https://github.com/rm-hull/piitag/commit/c88568043581435190538a63ebc09e2a58e39918))

- **deps**: Bump GitHub Actions workflow versions
  ([`20769bb`](https://github.com/rm-hull/piitag/commit/20769bba80e18996ca9dad2391c8ced7a8adf1a2))

- **deps**: Bump peter-evans/create-pull-request from 8.1.3 to 8.1.4
  ([#28](https://github.com/rm-hull/piitag/pull/28),
  [`6da137d`](https://github.com/rm-hull/piitag/commit/6da137dc94a10b9faee3e2cc78224e498637b15b))

- **deps-dev**: Bump uv from 0.13.10 to 0.13.12 ([#26](https://github.com/rm-hull/piitag/pull/26),
  [`98edb94`](https://github.com/rm-hull/piitag/commit/98edb94ce5b462856ea273bb2ac70b02a87deb33))

- **deps-dev**: Bump uv from 0.13.12 to 0.13.13 ([#27](https://github.com/rm-hull/piitag/pull/27),
  [`e51354a`](https://github.com/rm-hull/piitag/commit/e51354aa6bebd692821c370295356a8739ffff2c))

- **deps-dev**: Bump uv from 0.13.13 to 0.13.17 ([#29](https://github.com/rm-hull/piitag/pull/29),
  [`7daaa23`](https://github.com/rm-hull/piitag/commit/7daaa2305f5626bb552e029a85371749f831452c))

- **deps-dev**: Bump uv from 0.13.6 to 0.13.7 ([#21](https://github.com/rm-hull/piitag/pull/21),
  [`97251c5`](https://github.com/rm-hull/piitag/commit/97251c5266dc12ea44834cae577804e874e722d1))

- **deps-dev**: Bump uv from 0.13.7 to 0.13.9 ([#23](https://github.com/rm-hull/piitag/pull/23),
  [`9561774`](https://github.com/rm-hull/piitag/commit/9561774f63bb6cb2de53a60268480886f26a3167))

- **deps-dev**: Bump uv from 0.13.9 to 0.13.10 ([#24](https://github.com/rm-hull/piitag/pull/24),
  [`2a98955`](https://github.com/rm-hull/piitag/commit/2a98955e47f967266dc92e042abf3c8653764d57))

### Chores

- Migrate dev dependencies to uv dependency groups
  ([`192ca0f`](https://github.com/rm-hull/piitag/commit/192ca0fb4d245ea8981d36ba474eca507aed1e83))

- Update CI workflow to use uv dependency groups
  ([`48f6b7d`](https://github.com/rm-hull/piitag/commit/48f6b7df45766fab0fd66d4eda86665dc0c08a0e))

### Code Style

- Format tag filtering list comprehension
  ([`5554892`](https://github.com/rm-hull/piitag/commit/5554892c042aff019183be50767e067b5849fb10))


## v0.1.3 (2026-11-02)

### Bug Fixes

- Update model revision to v0.4.2 ([#20](https://github.com/rm-hull/piitag/pull/20),
  [`55128fe`](https://github.com/rm-hull/piitag/commit/55128fe3e8fbbdab252f02fcc4da689b874b797a))

### Build System

- **deps**: Bump actions/download-artifact from 7 to 8
  ([#8](https://github.com/rm-hull/piitag/pull/8),
  [`1070e64`](https://github.com/rm-hull/piitag/commit/1070e645c82f98683076e3dbbc66a8a0a765a5c4))

- **deps**: Bump astral-sh/setup-uv from 10.1.0 to 10.2.0
  ([#9](https://github.com/rm-hull/piitag/pull/9),
  [`47f1125`](https://github.com/rm-hull/piitag/commit/47f1125ad8c1a71db43642839e7751efdd4a8240))

- **deps**: Bump astral-sh/setup-uv from 10.2.0 to 10.3.0
  ([#14](https://github.com/rm-hull/piitag/pull/14),
  [`1fcbc4a`](https://github.com/rm-hull/piitag/commit/1fcbc4a6739617846e6a25a6b1ed5eb7793df7ce))

- **deps**: Bump astral-sh/setup-uv from 10.3.0 to 10.3.2
  ([#16](https://github.com/rm-hull/piitag/pull/16),
  [`e93aa6f`](https://github.com/rm-hull/piitag/commit/e93aa6f122d37c864c68d3e8df1a5498ae15dbf2))

- **deps**: Bump astral-sh/setup-uv from 10.3.2 to 10.3.3
  ([#19](https://github.com/rm-hull/piitag/pull/19),
  [`b1274dd`](https://github.com/rm-hull/piitag/commit/b1274ddfa777bdc363baa0f4051d22febfb10467))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([#11](https://github.com/rm-hull/piitag/pull/11),
  [`97bb79b`](https://github.com/rm-hull/piitag/commit/97bb79b4f3e9e65983c5574a1201cfd8c3298350))

- **deps**: Update lockfile dependencies
  ([`790ddb4`](https://github.com/rm-hull/piitag/commit/790ddb427390e83a7c30de9351e08af2859b2bbb))

- **deps-dev**: Bump uv from 0.12.15 to 0.12.18 ([#10](https://github.com/rm-hull/piitag/pull/10),
  [`ea6d4af`](https://github.com/rm-hull/piitag/commit/ea6d4af3a5270a8f4589e2ce89aa442a4ee63698))

- **deps-dev**: Bump uv from 0.12.18 to 0.12.21 ([#12](https://github.com/rm-hull/piitag/pull/12),
  [`f3136d7`](https://github.com/rm-hull/piitag/commit/f3136d747c0e311e833df16a8f07e1be3a13b8b3))

- **deps-dev**: Bump uv from 0.12.21 to 0.12.23 ([#13](https://github.com/rm-hull/piitag/pull/13),
  [`2ff3293`](https://github.com/rm-hull/piitag/commit/2ff3293ac41c398d498d6b0f2ee766aeda5c619b))

- **deps-dev**: Bump uv from 0.12.23 to 0.13.1 ([#15](https://github.com/rm-hull/piitag/pull/15),
  [`ff8552c`](https://github.com/rm-hull/piitag/commit/ff8552c0a8af1e6728d05eb82aab3648d5b66000))

- **deps-dev**: Bump uv from 0.13.1 to 0.13.5 ([#17](https://github.com/rm-hull/piitag/pull/17),
  [`3aad6fa`](https://github.com/rm-hull/piitag/commit/3aad6fa2e4b7c0444844f5db05509e25e4d6fa44))

- **deps-dev**: Bump uv from 0.13.5 to 0.13.6 ([#18](https://github.com/rm-hull/piitag/pull/18),
  [`3c4e319`](https://github.com/rm-hull/piitag/commit/3c4e319ab4aa8ee92fe881f9672bd3dd07ef8ae5))

### Chores

- **ci**: Change automated model update commit to fix type
  ([`d329338`](https://github.com/rm-hull/piitag/commit/d329338196dded8e81c972c4414110f520d6bbd3))

- **ci**: Guard model update steps with update_needed check
  ([`5648206`](https://github.com/rm-hull/piitag/commit/56482067a72ff079d0fd2adc1a2a09bc02111ae0))


## v0.1.2 (2026-09-20)

### Bug Fixes

- Update model revision to v0.4.0 ([#7](https://github.com/rm-hull/piitag/pull/7),
  [`d5b7efd`](https://github.com/rm-hull/piitag/commit/d5b7efd0531c3e783e2c654b4215e82a513f3439))

### Build System

- **model**: Automate model revision updates via CI
  ([`efd54b2`](https://github.com/rm-hull/piitag/commit/efd54b2677d5ab1c58da4024c7dc256bfa242cab))

### Documentation

- Add link to Hugging Face repository in README [skip ci]
  ([`2dc56ed`](https://github.com/rm-hull/piitag/commit/2dc56edd78430fe4a897d323084470ef5604fa16))


## v0.1.1 (2026-09-20)

### Bug Fixes

- **model**: Add explicit Protocol for tokenizer
  ([`ad698ef`](https://github.com/rm-hull/piitag/commit/ad698eff2582f77c2d66f98ff67fff4accf263fe))

### Build System

- **deps**: Bump actions/download-artifact from 7 to 8
  ([#1](https://github.com/rm-hull/piitag/pull/1),
  [`9f412a3`](https://github.com/rm-hull/piitag/commit/9f412a3769fe0850189dcfd2db687241df14e622))

- **deps**: Bump actions/upload-artifact from 6 to 7
  ([#3](https://github.com/rm-hull/piitag/pull/3),
  [`a511ed9`](https://github.com/rm-hull/piitag/commit/a511ed96fac051e94ee07925ee905ec9fd37ece1))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([#2](https://github.com/rm-hull/piitag/pull/2),
  [`c6e28d0`](https://github.com/rm-hull/piitag/commit/c6e28d06f04d3d29f951490e544ec861e98228ce))

- **deps-dev**: Bump uv from 0.9.17 to 0.12.15 ([#4](https://github.com/rm-hull/piitag/pull/4),
  [`2eb0335`](https://github.com/rm-hull/piitag/commit/2eb0335d8e3422a9d3c48f54667a7ab617a948c4))

- **deps-dev**: Bump uv from 0.9.17 to 0.12.16
  ([`7332ed7`](https://github.com/rm-hull/piitag/commit/7332ed753044c5874683f38f0fd291c54e0875e4))


## v0.1.0 (2026-09-20)

- Initial Release
